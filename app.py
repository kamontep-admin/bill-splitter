from flask import Flask, request, render_template_string

app = Flask(__name__)

HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="th">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>ระบบหารค่าอาหารกับเพื่อน</title>
    <style>
        body { font-family: 'Segoe UI', Tahoma, sans-serif; background: #f4f7f6; padding: 20px; }
        .container { max-width: 600px; margin: auto; background: white; padding: 25px; border-radius: 12px; box-shadow: 0 4px 10px rgba(0,0,0,0.1); }
        h2 { color: #2c3e50; text-align: center; }
        label { font-weight: bold; display: block; margin-top: 12px; }
        input, textarea { width: 100%; padding: 10px; margin-top: 5px; border: 1px solid #ccc; border-radius: 6px; box-sizing: border-box; }
        .checkbox-group { margin-top: 12px; }
        .checkbox-group input { width: auto; }
        button { width: 100%; padding: 12px; background: #27ae60; color: white; border: none; border-radius: 6px; font-size: 16px; margin-top: 20px; cursor: pointer; }
        button:hover { background: #219150; }
        .error { background: #fdecea; color: #c0392b; padding: 10px; border-radius: 6px; margin-top: 15px; }
        .result { background: #eafaf1; padding: 15px; border-radius: 6px; margin-top: 20px; border-left: 5px solid #27ae60; }
        ul { padding-left: 20px; }
    </style>
</head>
<body>
<div class="container">
    <h2>🍽️ ระบบหารค่าอาหารและเครื่องดื่ม</h2>
    <form method="POST">
        <label>1. รายชื่อเพื่อน (คั่นด้วยเครื่องหมายจุลภาค , )</label>
        <input type="text" name="friends" placeholder="เช่น นนท์, มายด์, เตย, บอส" value="{{ friends_input }}" required>

        <label>2. รายการอาหารและราคา (บรรทัดละ 1 อย่าง รูปแบบ: ชื่อเมนู=ราคา)</label>
        <textarea name="items" rows="5" placeholder="เช่น&#10;หมูกระทะ=500&#10;น้ำอัดลม=80&#10;เฟรนช์ฟรายส์=120" required>{{ items_input }}</textarea>

        <div class="checkbox-group">
            <input type="checkbox" name="service_charge" id="sc" {% if sc_checked %}checked{% endif %}>
            <label for="sc" style="display:inline;">คิด Service Charge 10%</label>
        </div>
        <div class="checkbox-group">
            <input type="checkbox" name="vat" id="vat" {% if vat_checked %}checked{% endif %}>
            <label for="vat" style="display:inline;">คิดภาษีมูลค่าเพิ่ม (VAT 7%)</label>
        </div>

        <button type="submit">คำนวณยอดเงิน</button>
    </form>

    {% if error %}
        <div class="error">⚠️ {{ error }}</div>
    {% endif %}

    {% if result %}
        <div class="result">
            <h3>สรุปยอดค่าใช้จ่าย</h3>
            <p><strong>ค่าอาหารรวม:</strong> {{ "%.2f"|format(result.subtotal) }} บาท</p>
            <p><strong>Service Charge (10%):</strong> {{ "%.2f"|format(result.sc_amount) }} บาท</p>
            <p><strong>VAT (7%):</strong> {{ "%.2f"|format(result.vat_amount) }} บาท</p>
            <p><strong>ยอดสุทธิทั้งหมด:</strong> {{ "%.2f"|format(result.grand_total) }} บาท</p>
            <hr>
            <h4>💰 ยอดที่ต้องจ่ายรายคน ({{ result.friends|length }} คน):</h4>
            <ul>
                {% for friend in result.friends %}
                    <li><strong>{{ friend }}:</strong> {{ "%.2f"|format(result.per_person) }} บาท</li>
                {% endfor %}
            </ul>
        </div>
    {% endif %}
</div>
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def index():
    error = None
    result = None
    friends_input = ""
    items_input = ""
    sc_checked = False
    vat_checked = False

    if request.method == "POST":
        friends_input = request.form.get("friends", "")
        items_input = request.form.get("items", "")
        sc_checked = "service_charge" in request.form
        vat_checked = "vat" in request.form

        friend_list = []
        for name in friends_input.split(","):
            clean_name = name.strip()
            if clean_name != "":
                friend_list.append(clean_name)

        if len(friend_list) == 0:
            error = "กรุณากรอกรายชื่อเพื่อนอย่างน้อย 1 คน"
        else:
            subtotal = 0.0
            lines = items_input.strip().split("\n")
            
            for line in lines:
                if "=" not in line:
                    error = f"รูปแบบรายการ '{line}' ไม่ถูกต้อง (ต้องมีเครื่องหมาย = คั่นระหว่างชื่อกับราคา)"
                    break
                
                parts = line.split("=")
                item_name = parts[0].strip()
                price_str = parts[1].strip()

                if item_name == "":
                    error = "พบรายการที่ไม่ได้ระบุชื่ออาหาร"
                    break

                try:
                    price = float(price_str)
                    if price <= 0:
                        error = f"ราคาของ '{item_name}' ต้องมากกว่า 0 บาท"
                        break
                    subtotal += price
                except ValueError:
                    error = f"ราคาของ '{item_name}' ({price_str}) ไม่ใช่ตัวเลขที่ถูกต้อง"
                    break

            if error is None:
                sc_amount = subtotal * 0.10 if sc_checked else 0.0
                vat_amount = (subtotal + sc_amount) * 0.07 if vat_checked else 0.0
                grand_total = subtotal + sc_amount + vat_amount
                per_person = grand_total / len(friend_list)

                result = {
                    "subtotal": subtotal,
                    "sc_amount": sc_amount,
                    "vat_amount": vat_amount,
                    "grand_total": grand_total,
                    "friends": friend_list,
                    "per_person": per_person
                }

    return render_template_string(
        HTML_TEMPLATE,
        error=error,
        result=result,
        friends_input=friends_input,
        items_input=items_input,
        sc_checked=sc_checked,
        vat_checked=vat_checked
    )

if __name__ == "__main__":
    app.run(debug=True)