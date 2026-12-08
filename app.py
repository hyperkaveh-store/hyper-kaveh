
import os
from flask import Flask, render_template_string

app = Flask(__name__)

# ساخت خودکار پوشه عکس ها
os.makedirs("static/images", exist_ok=True)

# محصولات هایپر کاوه
products = [
    {
        "name": "برنج ایرانی",
        "price": "3,450,000",
        "category": "مواد غذایی",
        "image": "rice.jpg"
    },
    {
        "name": "روغن مایع بزرگ",
        "price": "550,000",
        "category": "مواد غذایی",
        "image": "oil.jpg"
    },
    {
        "name": "قند کیلویی",
        "price": "350,000",
        "category": "مواد غذایی",
        "image": "ghand.jpg"
    },
    {
        "name": "شکر کیلویی",
        "price": "400,000",
        "category": "مواد غذایی",
        "image": "sugar.jpg"
    },
    {
        "name": "ماکارونی",
        "price": "70,000",
        "category": "مواد غذایی",
        "image": "pasta.jpg"
    },
    {
        "name": "چای",
        "price": "650,000",
        "category": "نوشیدنی",
        "image": "tea.jpg"
    }
]

html = """
<!DOCTYPE html>
<html lang="fa" dir="rtl">
<head>
<meta charset="UTF-8">
<meta name="viewport"
content="width=device-width, initial-scale=1.0">

<title>هایپر کاوه</title>

<style>
* {
    box-sizing: border-box;
}

body {
    margin: 0;
    font-family: Tahoma, sans-serif;
    background: #f3f6f3;
    color: #222;
}

header {
    background: #145536;
    color: white;
    padding: 28px 15px;
    text-align: center;
}

header h1 {
    margin: 0;
    font-size: 30px;
}

header p {
    color: #d5efdc;
}

.banner {
    background: #e0f0e5;
    margin: 15px;
    padding: 22px;
    border-radius: 16px;
    text-align: center;
    color: #145536;
}

.search {
    padding: 10px 15px;
}

.search input {
    width: 100%;
    padding: 15px;
    border: 1px solid #ddd;
    border-radius: 12px;
    font-size: 16px;
    outline: none;
}

main {
    padding: 15px;
}

h2 {
    color: #145536;
    margin-bottom: 18px;
}

.products {
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 12px;
}

.product {
    background: white;
    border-radius: 15px;
    padding: 12px;
    box-shadow: 0 3px 12px #0000000c;
}

.product img {
    width: 100%;
    height: 140px;
    object-fit: contain;
    border-radius: 10px;
}

.product h3 {
    font-size: 15px;
    margin: 10px 0;
}

.price {
    color: #16834b;
    font-weight: bold;
    font-size: 14px;
}

.category {
    color: #888;
    font-size: 12px;
}

footer {
    background: #145536;
    color: white;
    padding: 25px 15px;
    text-align: center;
    line-height: 2;
    margin-top: 25px;
}

.no-result {
    display: none;
    text-align: center;
    padding: 20px;
    color: #777;
}

</style>
</head>

<body>

<header>
    <h1>🛒 هایپر کاوه</h1>
    <p>خرید حضوری با بهترین قیمت</p>
</header>

<div class="banner">
    <h2>به هایپر کاوه خوش آمدید</h2>
    <p>تنوع محصولات، قیمت مناسب و خرید آسان</p>
</div>

<div class="search">
    <input
    type="text"
    id="search"
    placeholder="جستجوی محصولات..."
    oninput="searchProducts()">
</div>

<main>

<h2>محصولات فروشگاه</h2>

<div class="products">

{% for product in products %}

<div class="product">

    <img
    src="{{ url_for('static', filename='images/' + product.image) }}"
    alt="{{ product.name }}"
    onerror="this.style.display='none'">

    <h3>{{ product.name }}</h3>

    <p class="price">
        {{ product.price }} تومان
    </p>

    <span class="category">
        {{ product.category }}
    </span>

</div>

{% endfor %}

</div>

<div class="no-result" id="noResult">
    محصولی پیدا نشد!
</div>

</main>

<footer>
    <h3>هایپر کاوه</h3>
    <p>خرید فقط به صورت حضوری انجام می‌شود.</p>
    <p>برای خرید به فروشگاه مراجعه کنید.</p>
    <p>منتظر دیدارتان هستیم ❤️</p>
</footer>

<script>

function searchProducts() {

    let value = document
    .getElementById("search")
    .value.toLowerCase();

    let items = document.querySelectorAll(".product");

    let count = 0;

    items.forEach(function(item) {

        if (item.innerText.toLowerCase().includes(value)) {
            item.style.display = "block";
            count++;
        } else {
            item.style.display = "none";
        }

    });

    document.getElementById("noResult").style.display =
    count === 0 ? "block" : "none";

}

</script>

</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(html, products=products)

if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000,
        debug=False
    )
