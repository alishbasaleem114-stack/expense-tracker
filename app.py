import json
from pathlib import Path
from flask import Flask, request, redirect, render_template_string

app = Flask(__name__)
DATA_FILE = Path(r"C:\Users\Alishba\expenses.json")

HTML_PAGE = """
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Expense Tracker</title>
  <script src="https://cdn.tailwindcss.com"></script>
</head>
<body class="min-h-screen bg-gradient-to-br from-slate-950 via-indigo-950 to-slate-900 text-slate-100 py-10 px-4">
  <div class="max-w-2xl mx-auto space-y-6">

    <!-- Header & Total Card -->
    <div class="rounded-3xl bg-white/10 backdrop-blur-md border border-white/15 p-6 shadow-2xl flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4">
      <div>
        <span class="inline-flex items-center px-3 py-1 rounded-full text-xs font-medium bg-indigo-500/20 text-indigo-300 border border-indigo-400/30">
          Python + Flask + Tailwind
        </span>
        <h1 class="text-3xl font-bold tracking-tight mt-2 text-white">Expense Tracker</h1>
        <p class="text-sm text-slate-300 mt-0.5">Live data from expenses.json</p>
      </div>
      <div class="rounded-2xl bg-emerald-500/15 border border-emerald-400/30 px-5 py-3 text-left sm:text-right">
        <span class="text-xs uppercase tracking-widest text-emerald-300 block">Total Spent</span>
        <span class="text-3xl font-extrabold text-emerald-400">{{ total }}</span>
      </div>
    </div>

    <!-- Add Expense Form -->
    <form method="post" action="/add" class="rounded-3xl bg-white/10 backdrop-blur-md border border-white/15 p-5 shadow-xl grid grid-cols-1 sm:grid-cols-7 gap-3">
      <input
        type="text"
        name="name"
        placeholder="Item (e.g. Coffee)"
        required
        class="sm:col-span-3 rounded-2xl bg-slate-900/70 border border-white/15 px-4 py-3 text-sm text-white placeholder-slate-400 focus:outline-none focus:ring-2 focus:ring-indigo-400"
      />
      <input
        type="number"
        step="0.01"
        name="price"
        placeholder="Price"
        required
        class="sm:col-span-2 rounded-2xl bg-slate-900/70 border border-white/15 px-4 py-3 text-sm text-white placeholder-slate-400 focus:outline-none focus:ring-2 focus:ring-indigo-400"
      />
      <button
        type="submit"
        class="sm:col-span-2 rounded-2xl bg-indigo-500 hover:bg-indigo-400 text-white font-semibold text-sm py-3 px-4 transition shadow-lg shadow-indigo-500/25 cursor-pointer"
      >
        + Add Item
      </button>
    </form>

    <!-- Expenses List -->
    <div class="rounded-3xl bg-white/10 backdrop-blur-md border border-white/15 shadow-xl overflow-hidden">
      <div class="px-6 py-4 border-b border-white/10 flex items-center justify-between">
        <h2 class="text-sm font-semibold uppercase tracking-wider text-slate-200">Saved Expenses</h2>
        <span class="text-xs px-2.5 py-1 rounded-full bg-white/10 text-slate-200">{{ items|length }} items</span>
      </div>

      {% if items %}
        <ul class="divide-y divide-white/10">
          {% for item in items %}
            <li class="px-6 py-4 flex items-center justify-between hover:bg-white/5 transition">
              <div class="flex items-center gap-3">
                <span class="w-2.5 h-2.5 rounded-full bg-indigo-400"></span>
                <span class="font-medium text-white">{{ item.name }}</span>
              </div>
              <div class="flex items-center gap-4">
                <span class="px-3 py-1 rounded-xl bg-slate-900/60 border border-white/10 text-sm font-semibold text-emerald-300">
                  {{ item.price }}
                </span>
                <form method="post" action="/delete/{{ loop.index0 }}">
                  <button
                    type="submit"
                    class="text-xs px-3 py-1.5 rounded-xl bg-rose-500/15 hover:bg-rose-500/30 text-rose-300 border border-rose-400/30 transition cursor-pointer"
                  >
                    Delete
                  </button>
                </form>
              </div>
            </li>
          {% endfor %}
        </ul>
      {% else %}
        <div class="p-10 text-center text-sm text-slate-400">
          Abhi koi expense add nahi hua.
        </div>
      {% endif %}
    </div>

  </div>
</body>
</html>
"""


def load_expenses():
    if not DATA_FILE.exists():
        return []
    return json.loads(DATA_FILE.read_text(encoding="utf-8"))


def save_expenses(items):
    DATA_FILE.write_text(json.dumps(items, indent=2), encoding="utf-8")


@app.route("/")
def index():
    items = load_expenses()
    total = sum(float(x.get("price", 0)) for x in items)
    return render_template_string(HTML_PAGE, items=items, total=total)


@app.post("/add")
def add_expense():
    name = request.form.get("name", "").strip()
    price = request.form.get("price", "").strip()
    if name and price:
        items = load_expenses()
        items.append({"name": name, "price": float(price)})
        save_expenses(items)
    return redirect("/")


@app.post("/delete/<int:idx>")
def delete_expense(idx):
    items = load_expenses()
    if 0 <= idx < len(items):
        items.pop(idx)
        save_expenses(items)
    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True)