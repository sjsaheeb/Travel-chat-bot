import json
import pickle
import random
import re

from rapidfuzz import process

from nlp import preprocess

from database import (
    get_all_packages,
    get_package_by_name,
    get_all_destinations,
    save_booking,
    get_bookings,
    cancel_booking,
    recommend_packages
)

from api_services import (
    get_weather,
    convert_currency,
    get_travel_tip,
    get_map_link,
    get_ai_response
)

from context import (
    set_context,
    get_context
)

from learning import (
    get_learned_response
)


class ChatBot:

    def __init__(self):

        self.model = pickle.load(
            open("models/model.pkl", "rb")
        )

        self.vectorizer = pickle.load(
            open("models/vectorizer.pkl", "rb")
        )

        with open("intents.json", "r", encoding="utf-8") as file:

            self.intents = json.load(file)

        self.happy_words = [
            "happy",
            "great",
            "awesome"
        ]

        self.sad_words = [
            "sad",
            "upset",
            "bad"
        ]

    # =========================
    # NLP INTENT
    # =========================

    def predict_intent(self, user_input):

        cleaned = preprocess(user_input)

        X = self.vectorizer.transform([cleaned])

        prediction = self.model.predict(X)[0]

        probability = max(
            self.model.predict_proba(X)[0]
        )

        return prediction, probability

    # =========================
    # EMOTION
    # =========================

    def detect_emotion(self, text):

        text = text.lower()

        if any(word in text for word in self.happy_words):

            return "happy"

        if any(word in text for word in self.sad_words):

            return "sad"

        return "neutral"

    # =========================
    # DESTINATION SEARCH
    # =========================

    def find_destination(self, user_input):

        destinations = get_all_destinations()

        match = process.extractOne(
            user_input,
            destinations,
            score_cutoff=70
        )

        if match:

            return match[0]

        return None

    def is_package_query(self, text):

        package_words = [
            "package",
            "packages",
            "pakage",
            "pakages",
            "pkg",
            "trip",
            "trips",
            "tour",
            "tours",
        ]

        return any(word in text for word in package_words)

    def format_packages(self, packages):

        response = "Available Packages:\n\n"

        for package in packages:

            response += (
                f"{package[0]} | "
                f"{package[1]} | "
                f"${package[2]}\n"
            )

        response += (
            "\nTo book, type:\n"
            "book DestinationName YourName"
        )

        return response

    def extract_customer_name(self, user_input):

        patterns = [
            r"\bmy\s+name\s+is\s+(.+)$",
            r"\bmy\s+name\s+(.+)$",
            r"\bname\s+is\s+(.+)$",
            r"\bname\s+(.+)$",
        ]

        for pattern in patterns:

            match = re.search(
                pattern,
                user_input,
                re.IGNORECASE
            )

            if match:

                name = match.group(1).strip(" .,!?:;")

                if name:

                    return name

        return None

    def parse_booking_details(self, user_input):

        destination = self.find_destination(
            user_input
        )

        customer_name = self.extract_customer_name(
            user_input
        )

        if customer_name:

            return destination, customer_name

        if not destination:

            return None, None

        text_without_book = re.sub(
            r"\bbook\b",
            "",
            user_input,
            flags=re.IGNORECASE
        )

        text_without_destination = re.sub(
            re.escape(destination),
            "",
            text_without_book,
            count=1,
            flags=re.IGNORECASE
        )

        customer_name = text_without_destination.strip(" .,!?:;")

        if customer_name:

            return destination, customer_name

        return destination, None

    def create_booking_response(self, customer_name, destination):

        package = get_package_by_name(
            destination
        )

        if not package:

            return (
                "I couldn't find that destination.\n"
                "Try: book Bali YourName"
            )

        name, category, price, desc = package

        save_booking(
            customer_name,
            name,
            price
        )

        set_context(
            "customer_name",
            customer_name
        )

        set_context(
            "favorite_destination",
            name
        )

        set_context(
            "pending_booking",
            False
        )

        return (
            f"Booking Successful!\n\n"
            f"Customer: {customer_name}\n"
            f"Destination: {name}\n"
            f"Price: ${price}"
        )

    def format_package_detail(self, destination):

        result = get_package_by_name(
            destination
        )

        if not result:

            return None

        name, category, price, desc = result

        set_context(
            "favorite_destination",
            name
        )

        return (
            f"{name}\n\n"
            f"Category: {category}\n"
            f"Price: ${price}\n"
            f"{desc}\n\n"
            f"To book, type:\n"
            f"book {name} YourName"
        )

    # =========================
    # MAIN AI ENGINE
    # =========================

    def get_response(self, user_input):

        if not user_input:

            return "I didn't hear anything."

        # Save last search
        set_context("last_search", user_input)

        # Emotion detection
        emotion = self.detect_emotion(user_input)

        if emotion == "happy":

            return "I'm glad to hear that 😊"

        elif emotion == "sad":

            return "I'm sorry to hear that 😔"

        # Learned responses
        learned = get_learned_response(user_input)

        if learned:

            return learned

        text = user_input.lower()

        # Handle explicit commands before fuzzy destination matching.
        if "weather" in text:

            words = user_input.split()

            city = words[-1]

            return get_weather(city)

        if "convert" in text:

            pattern = r'(\d+)\s+([A-Za-z]+)\s+to\s+([A-Za-z]+)'

            match = re.search(
                pattern,
                user_input
            )

            if match:

                amount = float(match.group(1))

                from_currency = match.group(2).upper()

                to_currency = match.group(3).upper()

                return convert_currency(
                    amount,
                    from_currency,
                    to_currency
                )

            return (
                "Example:\n"
                "convert 100 USD to LKR"
            )

        if "map" in text:

            destination = self.find_destination(
                user_input
            )

            if destination:

                return get_map_link(destination)

            return (
                "Please mention destination.\n"
                "Example:\n"
                "map Bali"
            )

        if self.is_package_query(text) and "book" not in text:

            destination = self.find_destination(
                user_input
            )

            if destination:

                package_detail = self.format_package_detail(
                    destination
                )

                if package_detail:

                    return package_detail

            return self.format_packages(
                get_all_packages()
            )

        if "book" in text:

            destination, customer_name = self.parse_booking_details(
                user_input
            )

            if not destination:

                destination = get_context(
                    "favorite_destination"
                )

            if customer_name and destination:

                return self.create_booking_response(
                    customer_name,
                    destination
                )

            if destination:

                set_context(
                    "favorite_destination",
                    destination
                )

                set_context(
                    "pending_booking",
                    True
                )

                return (
                    f"I can book {destination} for you. "
                    "Please tell me your name.\n"
                    "Example: my name is YourName"
                )

            if customer_name:

                set_context(
                    "customer_name",
                    customer_name
                )

                set_context(
                    "pending_booking",
                    True
                )

                return (
                    f"Thanks, {customer_name}. Which destination "
                    "would you like to book?\n"
                    "Example: book Bali YourName"
                )

            set_context(
                "pending_booking",
                True
            )

            return (
                "Please tell me the destination and your name.\n"
                "Example: book Sri Lanka YourName"
            )

        customer_name = self.extract_customer_name(
            user_input
        )

        pending_destination = get_context(
            "favorite_destination"
        )

        if customer_name and pending_destination:

            return self.create_booking_response(
                customer_name,
                pending_destination
            )

        pending_booking = get_context(
            "pending_booking"
        )

        saved_customer_name = get_context(
            "customer_name"
        )

        if pending_booking and saved_customer_name:

            destination = self.find_destination(
                user_input
            )

            if destination:

                return self.create_booking_response(
                    saved_customer_name,
                    destination
                )

        if pending_booking and pending_destination:

            simple_name = re.fullmatch(
                r"[A-Za-z][A-Za-z ]{1,40}",
                user_input.strip()
            )

            if simple_name:

                return self.create_booking_response(
                    user_input.strip(),
                    pending_destination
                )

        if text.startswith("history"):

            parts = user_input.split()

            if len(parts) >= 2:

                customer_name = " ".join(parts[1:])

                bookings = get_bookings(
                    customer_name
                )

                if not bookings:

                    return "No bookings found."

                response = (
                    "Booking History:\n\n"
                )

                for booking in bookings:

                    response += (
                        f"{booking[0]} | "
                        f"${booking[1]} | "
                        f"{booking[2]}\n"
                    )

                return response

            return "Usage:\nhistory John"

        if text.startswith("cancel"):

            parts = user_input.split()

            if len(parts) >= 3:

                customer_name = parts[1]

                destination = parts[2]

                cancel_booking(
                    customer_name,
                    destination
                )

                return (
                    f"Booking cancelled for "
                    f"{destination}"
                )

            return (
                "Usage:\n"
                "cancel John Bali"
            )

        # =========================
        # DESTINATION SEARCH
        # =========================

        destination = self.find_destination(
            user_input
        )

        if destination:

            package_detail = self.format_package_detail(
                destination
            )

            if package_detail:

                return package_detail

        # =========================
        # PREDICT INTENT
        # =========================

        intent, confidence = self.predict_intent(
            user_input
        )

        low_confidence = confidence < 0.45

        # =========================
        # TRAVEL TIPS
        # =========================

        if (
                intent == "travel_tip"
                and (
                    not low_confidence
                    or "tip" in text
                    or "advice" in text
                )):

            return get_travel_tip()

        # =========================
        # SHOW PACKAGES
        # =========================

        if (
                intent == "packages"
                and (
                    not low_confidence
                    or "package" in text
                    or "packages" in text
                    or "trip" in text
                    or "tour" in text
                    or "available" in text
                )):

            packages = get_all_packages()

            return self.format_packages(
                packages
            )

        # =========================
        # RECOMMENDATIONS
        # =========================

        if (
                intent == "recommendation"
                and (
                    not low_confidence
                    or "recommend" in text
                    or "cheap" in text
                    or "budget" in text
                    or "luxury" in text
                    or "beach" in text
                )):

            text = user_input.lower()

            category = None

            max_price = None

            if "cheap" in text or "budget" in text:

                max_price = 600

            if "luxury" in text:

                category = "Luxury"

            if "beach" in text:

                category = "Beach"

            recommendations = recommend_packages(
                category,
                max_price
            )

            if not recommendations:

                return "No recommendations found."

            response = (
                "🤖 Personalized Recommendations:\n\n"
            )

            for r in recommendations:

                response += (
                    f"🌍 {r[0]} | "
                    f"{r[1]} | "
                    f"${r[2]}\n"
                )

            return response

        # =========================
        # NORMAL RESPONSES
        # =========================

        for item in self.intents["intents"]:

            if item["tag"] == intent:

                pattern_match = any(
                    pattern.lower() in text
                    or text in pattern.lower()
                    for pattern in item["patterns"]
                )

                if not low_confidence or pattern_match:

                    return random.choice(
                        item["responses"]
                    )

        ai_response = get_ai_response(user_input)

        if ai_response:

            return ai_response

        # =========================
        # PERSONALIZED MEMORY
        # =========================

        favorite = get_context(
            "favorite_destination"
        )

        if favorite:

            return (
                f"You seem interested in "
                f"{favorite} 🌍"
            )

        return (
            "Sorry, I didn't understand that.\n"
            "Try asking about weather, "
            "maps, travel tips, "
            "packages, or bookings."
        )
