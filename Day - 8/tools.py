import csv, os
import chromadb
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain.tools import tool

load_dotenv()  # reads GROQ_API_KEY from .env
llm = ChatGroq(model="openai/gpt-oss-120b", temperature=0.2, max_retries=3)

MENU = {
    "cotton t-shirt": 499,
    "denim jeans": 1299,
    "formal shirt": 999,
    "summer dress": 1499,
    "hoodie": 1199,
    "kurta": 899,
}

SIZES = ["S", "M", "L", "XL"]

ORDER_FIELDS = ["name", "item", "size", "qty", "date", "custom_note", "total"]


def save_order(order: dict, path: str = "data/orders.csv") -> None:
    """Append one approved clothing order to the orders file."""
    os.makedirs("data", exist_ok=True)
    is_new = not os.path.exists(path) or os.path.getsize(path) == 0
    with open(path, "a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=ORDER_FIELDS, extrasaction="ignore")
        if is_new:
            writer.writeheader()
        writer.writerow(order)


HOURS = {
    "monday": "9 am to 9 pm",
    "tuesday": "9 am to 9 pm",
    "wednesday": "9 am to 9 pm",
    "thursday": "9 am to 9 pm",
    "friday": "9 am to 9 pm",
    "saturday": "9 am to 9 pm",
    "sunday": "9 am to 9 pm",
}

# Sample policies. Replace with your real store details.
FAQS = {
    "delivery":     "Delivery availability and charges depend on your location. The store owner confirms delivery for each order.",
    "payment":      "We accept cash, UPI and card payments.",
    "sizes":        "Sizes available are S, M, L and XL. If you are between two sizes, we suggest the larger one for a relaxed fit.",
    "occasions":    "We have outfits for casual wear, office wear, parties, weddings and festivals.",
    "gift":         "Gift wrapping with a greeting card is available on request.",
    "bulk":         "Bulk orders are accepted for events, teams and uniforms. Bulk pricing needs the store owner's approval.",
    "returns":      "Returns, exchanges and refunds need confirmation from the store owner. Please contact the store with your order details.",
    "care_wash":    "Wash dark clothes inside out in cold water to keep the colour. Wash new jeans separately for the first few washes.",
    "care_cotton":  "Cotton T-shirts and kurtas: machine wash gentle, dry in shade, and iron on medium heat.",
    "care_hoodie":  "Wash hoodies inside out on a gentle cycle and dry flat or in shade to avoid shrinking.",
    "styling":      "Jeans with a cotton T-shirt suit casual wear. A formal shirt works for office. A kurta suits festivals. A summer dress suits parties.",
    "pickup":       "Store pickup is available during store hours: 9 am to 9 pm every day.",
    "discounts":    "We do not offer any discount unless the store owner approves it.",
    "restricted":   "We only assist with Urban Threads Clothing Store products, outfit recommendations, orders and clothing care.",
}

client = chromadb.PersistentClient(path="data/chroma")
faq = client.get_or_create_collection(name="urban_threads_faq")
faq.upsert(ids=list(FAQS.keys()), documents=list(FAQS.values()))


@tool
def get_price(item: str, qty: int = 1) -> str:
    """Get the total price in rupees for a quantity of one clothing item.

    Args:
        item: Clothing item, e.g. "cotton t-shirt", "denim jeans" or "hoodie"
        qty: How many pieces the customer wants
    """
    price = MENU.get(item.lower().strip())
    if price is None:
        return f"'{item}' is not in our catalogue. Available items: {', '.join(MENU)}."
    return f"{qty} x {item} = Rs {price * qty}"


@tool
def is_open(day: str) -> str:
    """Check Urban Threads Clothing Store's opening hours for a day of the week, e.g. "sunday"."""
    hours = HOURS.get(day.lower().strip())
    return f"Urban Threads is open {hours} on {day}." if hours else f"'{day}' is not a valid day of the week."


@tool
def search_faq(question: str) -> str:
    """Search Urban Threads Clothing Store policies, sizes, outfit and styling advice,
    clothing care tips, delivery, payment, gift wrapping and returns.
    Use for any question about store rules, care tips or services, not for prices or hours."""
    results = faq.query(query_texts=[question], n_results=3)
    return "\n".join(results["documents"][0])
