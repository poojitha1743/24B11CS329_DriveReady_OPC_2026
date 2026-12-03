import logging
from typing import Literal, Optional
from pydantic import BaseModel, Field
from langchain.agents import create_agent
from langgraph.types import interrupt
from tools import llm, MENU, get_price, is_open, search_faq, save_order

log = logging.getLogger("team")


class Order(BaseModel):
    name: str = Field(description="Customer's first name")
    item: Literal[
        "cotton t-shirt",
        "denim jeans",
        "formal shirt",
        "summer dress",
        "hoodie",
        "kurta",
    ] = Field(description="Clothing item from the Urban Threads catalogue, normalize plurals")
    size: Literal["S", "M", "L", "XL"] = Field(description="Clothing size: S, M, L or XL")
    qty: int = Field(description="Number of pieces", ge=1)
    date: str = Field(description="Delivery or pickup date as the customer said it")
    custom_note: str = Field(default="None", description="Gift note, occasion or special request")


class OrderCheck(BaseModel):
    complete: bool = Field(
        description="True only if name, clothing item, size, quantity and delivery/pickup date are ALL given"
    )
    order: Optional[Order] = Field(default=None, description="Fill only when complete is true")


SALES_PROMPT = """You are Sales & Support for Urban Threads Clothing Store.
Only answer clothing, fashion, pricing, size, occasion, styling and clothing care queries; politely decline unrelated topics.
Use get_price, is_open and search_faq; never guess prices or rules.
Never invent discounts or stock, and never promise delivery, returns, exchanges or refunds without the store owner's confirmation.
If the customer wants to order, make sure you have name, clothing item, size (S, M, L or XL), quantity, delivery/pickup date, and any gift note; ask for anything missing.
When an order is complete, tell them the total in Rs and that the store owner will confirm it. Under 60 words."""

sales_agent = create_agent(model=llm, tools=[get_price, is_open, search_faq], system_prompt=SALES_PROMPT)
checker = llm.with_structured_output(OrderCheck)


def sales(state: dict) -> dict:
    result = sales_agent.invoke({"messages": [{"role": "user", "content": state["message"]}]})
    update = {"reply": result["messages"][-1].content, "done": state.get("done", []) + ["sales"]}
    check = checker.invoke(state["message"])
    if check.complete and check.order:
        o = check.order.model_dump()
        o["total"] = MENU[o["item"]] * o["qty"]
        update["order"] = o
    log.info("sales: order=%s", update.get("order"))
    return update


def marketing(state: dict) -> dict:
    post = llm.invoke([
        ("system", "You write short, stylish Instagram posts for Urban Threads Clothing Store. "
                   "Under 40 words. Never invent item prices, discounts or offers the owner didn't give."),
        ("human", state["message"]),
    ]).content
    log.info("marketing: draft post written")
    return {
        "post": post,
        "reply": "Draft post for you to review:\n" + post,
        "done": state.get("done", []) + ["marketing"],
    }


def owner_approval(state: dict) -> dict:
    decision = interrupt({"question": "Approve this clothing order?", "order": state["order"]})
    approved = str(decision).strip().lower() in ("yes", "y")
    log.info("owner_approval: approved=%s", approved)
    return {"approved": approved}


def operations(state: dict) -> dict:
    o = state["order"]
    save_order(o)
    note_txt = f" · note: {o['custom_note']}" if o.get("custom_note") and o["custom_note"] != "None" else ""
    invoice = (
        f"INVOICE · Urban Threads Clothing Store\n"
        f"{o['name']} · {o['qty']} x {o['item']} (size {o['size']}){note_txt} · date {o['date']}\n"
        f"Total: Rs {o['total']}"
    )
    log.info("operations: saved and invoiced Rs %s", o["total"])
    return {
        "invoice": invoice,
        "reply": f"Confirmed, {o['name']}!\n{invoice}",
        "done": state.get("done", []) + ["operations"],
    }


def decline(state: dict) -> dict:
    log.info("decline: owner said no")
    return {"reply": "Sorry, we can't confirm this order right now. The store owner will contact you shortly."}
