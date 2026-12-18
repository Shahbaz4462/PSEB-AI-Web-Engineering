# Muhammad Shahbaz | IUB SE 4M | PSEB AI Web Engineering
from django.shortcuts import redirect, render

from .data import PRODUCTS
from .models import Order


def home(request):
    return render(request, "shop/home.html", {"products": PRODUCTS[:4]})


def product_list(request):
    category = request.GET.get("category", "all")
    items = PRODUCTS if category == "all" else [
        p for p in PRODUCTS if p["category"] == category]
    return render(request, "shop/products.html",
                  {"products": items, "category": category})


def add_to_cart(request, product_id):
    cart = request.session.get("cart", {})
    cart[str(product_id)] = cart.get(str(product_id), 0) + 1
    request.session["cart"] = cart
    return redirect("cart")


def cart_items(request):
    cart = request.session.get("cart", {})
    items, total = [], 0
    for product in PRODUCTS:
        qty = cart.get(str(product["id"]), 0)
        if qty:
            items.append({**product, "qty": qty,
                          "line_total": product["price"] * qty})
            total += product["price"] * qty
    return items, total


def cart(request):
    items, total = cart_items(request)
    return render(request, "shop/cart.html", {"items": items, "total": total})


def checkout(request):
    items, total = cart_items(request)
    message = ""
    if request.method == "POST":
        if total == 0:
            message = "Your cart is empty. Add a product first."
        else:
            Order.objects.create(
                customer_name=request.POST["name"],
                phone=request.POST["phone"],
                city=request.POST["city"],
                address=request.POST["address"],
                total=total,
            )
            request.session["cart"] = {}
            message = "Shukriya! Your order has been placed."
            total = 0
    return render(request, "shop/checkout.html",
                  {"items": items, "total": total, "message": message})
