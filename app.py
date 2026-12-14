from flask import Flask, request, render_template_string

app = Flask(__name__)

HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="th">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>หารค่าอาหารกับเพื่อน</title>
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Prompt:wght@300;400;500;600&display=swap" rel="stylesheet">
    <style>
        :root {
            --bg: #f8fafc;
            --card: #ffffff;
            --text-main: #0f172a;
            --text-muted: #64748b;
            --border: #e2e8f0;
            --primary: #10b981;
            --primary-hover: #059669;
            --primary-light: #ecfdf5;
            --danger-bg: #fef2f2;
            --danger-text: #dc2626;
        }

        * {
            box-sizing: border-box;
            margin: 0;
            padding: 0;
            font-family: 'Prompt', sans-serif;
        }

        body {
            background-color: var(--bg);
            color: var(--text-main);
            display: flex;
            justify-content: center;
            align-items: flex-start;
            min-height: 100vh;
            padding: 40px 16px;
        }

        .container {
            width: 100%;
            max-width: 480px;
            background: var(--card);
            border-radius: 20px;
            padding: 32px;
            box-shadow: 0 10px 25px -5px rgba(0, 0, 0, 0.04), 0 8px 10px -6px rgba(0, 0, 0, 0.01);
            border: 1px solid var(--border);
        }

        .header {
            text-align: center;
            margin-bottom: 28px;
        }

        .header-icon {
            display: inline-flex;
            align-items: center;
            justify-content: center;
            width: 48px;
            height: 48px;
            background: var(--primary-light);
            color: var(--primary);
            border-radius: 14px;
            font-size: 24px;
            margin-bottom: 12px;
        }

        .header h1 {
            font-size: 22px;
            font-weight: 600;
            letter-spacing: -0.02em;
        }

        .header p {
            font-size: 13px;
            color: var(--text-muted);
            margin-top: 4px;
        }

        .form-group {
            margin-bottom: 20px;
        }

        label.title-label {
            display: block;
            font-size: 14px;
            font-weight: 500;
            margin-bottom: 8px;
            color: var(--text-main);
        }

        .sub-hint {
            font-size: 12px;
            color: var(--text-muted);
            font-weight: 400;
        }

        input[type="text"], textarea {
            width: 100%;
            padding: 12px 14px;
            border: 1px solid var(--border);
            border-radius: 12px;
            font-size: 14px;
            color: var(--text-main);
            background: #fcfcfd;
            transition: all 0.2s ease;
        }

        input[type="text"]:focus, textarea:focus {
            outline: none;
            border-color: var(--primary);
            background: #ffffff;
            box-shadow: 0 0 0 3px rgba(16, 185, 129, 0.12);
        }

        textarea {
            resize: vertical;
            line-height: 1.6;
        }

        .toggles-box {
            background: #f8fafc;
            border: 1px solid var(--border);
            border-radius: 12px;
            padding: 4px 16px;
            margin-bottom: 24px;
        }

        .toggle-row {
            display: flex;
            justify-content: space-between;
            align-items: center;
            padding: 12px 0;
        }

        .toggle-row:not(:last-child) {
            border-bottom: 1px solid var(--border);
        }

        .toggle-label {
            font-size: 14px;
            color: var(--text-main);
            cursor: pointer;
        }

        /* สวิตช์เปิด-ปิดแบบ iOS */
        .switch {
            position: relative;
            display: inline-block;
            width: 44px;
            height: 24px;
        }

        .switch input {
            opacity: 0;
            width: 0;
            height: 0;
        }

        .slider {
            position: absolute;
            cursor: pointer;
            top: 0; left: 0; right: 0; bottom: 0;
            background-color: #cbd5e1;
            transition: .25s;
            border-radius: 34px;
        }

        .slider:before {
            position: absolute;
            content: "";
            height: 18px;
            width: 18px;
            left: 3px;
            bottom: 3px;
            background-color: white;
            transition: .25s;
            border-radius: 50%;
            box-shadow: 0 1px 3px rgba(0,0,0,0.2);
        }

        input:checked + .slider {
            background-color: var(--primary);
        }

        input:checked + .slider:before {
            transform: translateX(20px);
        }

        .btn-submit {
            width: 100%;
            padding: 14px;
            background: var(--primary);
            color: white;
            border: none;
            border-radius: 12px;
            font-size: 15px;
            font-weight: 500;
            cursor: pointer;
            transition: background 0.2s ease, transform 0.1s ease;
        }

        .btn-submit:hover {
            background: var(--primary-hover);
        }

        .btn-submit:active {
            transform: scale(0.99);
        }

        .error-box {
            background: var(--danger-bg);
            color: var(--danger-text);
            padding: 12px 16px;
            border-radius: 12px;
            font-size: 13px;
            margin-top: 20px;
            border: 1px solid #fecaca;
        }

        /* การ์ดใบเสร็จสรุปผล */
        .receipt {
            margin-top: 28px;
            padding-top: 24px;
            border-top: 2px dashed var(--border);
        }

        .receipt-title {
            font-size: 13px;
            text-transform: uppercase;
            letter-spacing: 0.05em;
            color: var(--text-muted);
            margin-bottom: 12px;
            font-weight: 600;
        }

        .summary-row {
            display: flex;
            justify-content: space-between;
            font-size: 14px;
            color: var(--text-muted);
            margin-bottom: 8px;
        }

        .summary-row.total {
            font-size: 16px;
            font-weight: 600;
            color: var(--text-main);
            margin-top: 12px;
            padding-top: 12px;
            border-top: 1px solid var(--border);
        }

        .per-person-card {
            background: var(--primary-light);
            border: 1px solid #a7f3d0;
            border-radius: 14px;
            padding: 16px;
            margin-top: 20px;
        }

        .per-person-header {
            font-size: 13px;
            color: #065f46;
            font-weight: 500;
            margin-bottom: 10px;
        }

        .friend-item {
            display: flex;
            justify-content: space-between;
            align-items: center;
            background: #ffffff;
            padding: 10px 14px;
            border-radius: 10px;
            margin-bottom: 6px;
            font-size: 14px;
        }

        .friend-item:last-child {
            margin-bottom: 0;
        }

        .friend-name {
            font-weight: 500;
            color: var(--text-main);
        }

        .friend-amount {
            font-weight: 600;
            color: var(--primary-hover);
        }
    </style>
</head>
<body>
<div class="container">
    <div class="header">
        <div class="header-icon">🧾</div>
        <h1>หารค่าอาหารกับเพื่อน</h1>
        <p>คำนวณยอดรวม ภาษี และหารเฉลี่ยอัตโนมัติ</p>
    </div>

    <form method="POST">
        <div class="form-group">
            <label class="title-label">รายชื่อเพื่อน <span class="sub-hint">(คั่นด้วยเครื่องหมาย , )</span></label>
            <input type="text" name="friends" placeholder="เช่น นนท์, มายด์, เตย, บอส" value="{{ friends_input }}" required>
        </div>

        <div class="form-group">
            <label class="title-label">รายการอาหารและราคา <span class="sub-hint">(ชื่อเมนู=ราคา)</span></label>
            <textarea name="items" rows="4" placeholder="หมูกระทะ=500&#10;น้ำอัดลม=80&#10;เฟรนช์ฟรายส์=120" required>{{ items_input }}</textarea>
        </div>

        <div class="toggles-box">
            <div class="toggle-row">
                <label class="toggle-label" for="sc">Service Charge 10%</label>
                <label class="switch">
                    <input type="checkbox" name="service_charge" id="sc" {% if sc_checked %}checked{% endif %}>
                    <span class="slider"></span>
                </label>
            </div>
            <div class="toggle-row">
                <label class="toggle-label" for="vat">ภาษีมูลค่าเพิ่ม (VAT 7%)</label>
                <label class="switch">
                    <input type="checkbox" name="vat" id="vat" {% if vat_checked %}checked{% endif %}>
                    <span class="slider"></span>
                </label>
            </div>
        </div>

        <button type="submit" class="btn-submit">คำนวณยอดเงิน</button>
    </form>

    {% if error %}
        <div class="error-box">⚠️ {{ error }}</div>
    {% endif %}

    {% if result %}
        <div class="receipt">
            <div class="receipt-title">สรุปรายละเอียดบิล</div>
            <div class="summary-row">
                <span>ค่าอาหารรวม</span>
                <span>{{ "%.2f"|format(result.subtotal) }} ฿</span>
            </div>
            <div class="summary-row">
                <span>Service Charge (10%)</span>
                <span>{{ "%.2f"|format(result.sc_amount) }} ฿</span>
            </div>
            <div class="summary-row">
                <span>VAT (7%)</span>
                <span>{{ "%.2f"|format(result.vat_amount) }} ฿</span>
            </div>
            <div class="summary-row total">
                <span>ยอดสุทธิทั้งหมด</span>
                <span>{{ "%.2f"|format(result.grand_total) }} ฿</span>
            </div>

            <div class="per-person-card">
                <div class="per-person-header">ยอดที่ต้องจ่ายรายคน ({{ result.friends|length }} คน)</div>
                {% for friend in result.friends %}
                    <div class="friend-item">
                        <span class="friend-name">{{ friend }}</span>
                        <span class="friend-amount">{{ "%.2f"|format(result.per_person) }} ฿</span>
                    </div>
                {% endfor %}
            </div>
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
