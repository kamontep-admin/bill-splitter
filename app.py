from flask import Flask, request, render_template_string
import random
import math

app = Flask(__name__)

HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="th">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>BillMate — ระบบหารค่าอาหารอัจฉริยะ</title>
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Prompt:wght@300;400;500;600;700&display=swap" rel="stylesheet">
    <style>
        :root {
            --bg-gradient: linear-gradient(135deg, #f0fdf4 0%, #f8fafc 50%, #eff6ff 100%);
            --card: #ffffff;
            --text-main: #0f172a;
            --text-muted: #64748b;
            --border: #e2e8f0;
            --primary: #10b981;
            --primary-hover: #059669;
            --primary-light: #ecfdf5;
            --accent: #3b82f6;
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
            background: var(--bg-gradient);
            color: var(--text-main);
            display: flex;
            justify-content: center;
            align-items: flex-start;
            min-height: 100vh;
            padding: 36px 16px;
        }

        .container {
            width: 100%;
            max-width: 540px;
            background: var(--card);
            border-radius: 24px;
            padding: 32px;
            box-shadow: 0 20px 40px -15px rgba(15, 23, 42, 0.08), 0 0 0 1px rgba(226, 232, 240, 0.8);
        }

        .header {
            text-align: center;
            margin-bottom: 24px;
        }

        .badge {
            display: inline-block;
            background: var(--primary-light);
            color: var(--primary-hover);
            font-size: 12px;
            font-weight: 600;
            padding: 4px 12px;
            border-radius: 99px;
            margin-bottom: 10px;
        }

        .header h1 {
            font-size: 26px;
            font-weight: 700;
            letter-spacing: -0.02em;
            color: var(--text-main);
        }

        .header p {
            font-size: 13.5px;
            color: var(--text-muted);
            margin-top: 4px;
        }

        /* แถบสลับโหมด 4 ปุ่ม */
        .mode-tabs {
            display: grid;
            grid-template-columns: repeat(4, 1fr);
            gap: 6px;
            background: #f1f5f9;
            padding: 6px;
            border-radius: 14px;
            margin-bottom: 24px;
        }

        .tab-btn {
            border: none;
            background: transparent;
            padding: 10px 4px;
            border-radius: 10px;
            font-size: 12.5px;
            font-weight: 500;
            color: var(--text-muted);
            cursor: pointer;
            transition: all 0.2s ease;
            display: flex;
            flex-direction: column;
            align-items: center;
            gap: 4px;
        }

        .tab-btn .icon {
            font-size: 18px;
        }

        .tab-btn:hover {
            color: var(--text-main);
        }

        .tab-btn.active {
            background: #ffffff;
            color: var(--primary-hover);
            font-weight: 600;
            box-shadow: 0 2px 8px rgba(0, 0, 0, 0.06);
        }

        /* กล่องอธิบายโหมด */
        .mode-hint {
            background: #f8fafc;
            border-left: 3px solid var(--primary);
            padding: 10px 14px;
            border-radius: 0 10px 10px 0;
            font-size: 12.5px;
            color: var(--text-muted);
            margin-bottom: 20px;
            line-height: 1.5;
        }

        .form-group {
            margin-bottom: 18px;
        }

        label.title-label {
            display: block;
            font-size: 13.5px;
            font-weight: 600;
            margin-bottom: 6px;
            color: var(--text-main);
        }

        .sub-hint {
            font-size: 12px;
            color: var(--text-muted);
            font-weight: 400;
        }

        input[type="text"], textarea, select {
            width: 100%;
            padding: 12px 14px;
            border: 1px solid var(--border);
            border-radius: 12px;
            font-size: 14px;
            color: var(--text-main);
            background: #fcfcfd;
            transition: all 0.2s ease;
        }

        input[type="text"]:focus, textarea:focus, select:focus {
            outline: none;
            border-color: var(--primary);
            background: #ffffff;
            box-shadow: 0 0 0 4px rgba(16, 185, 129, 0.12);
        }

        textarea {
            resize: vertical;
            line-height: 1.6;
        }

        .toggles-box {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 10px;
            margin-bottom: 22px;
        }

        .toggle-card {
            display: flex;
            justify-content: space-between;
            align-items: center;
            background: #f8fafc;
            border: 1px solid var(--border);
            border-radius: 12px;
            padding: 10px 14px;
            cursor: pointer;
        }

        .toggle-label {
            font-size: 13px;
            font-weight: 500;
            color: var(--text-main);
            cursor: pointer;
        }

        .switch {
            position: relative;
            display: inline-block;
            width: 38px;
            height: 22px;
            flex-shrink: 0;
        }

        .switch input { opacity: 0; width: 0; height: 0; }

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
            height: 16px;
            width: 16px;
            left: 3px;
            bottom: 3px;
            background-color: white;
            transition: .25s;
            border-radius: 50%;
        }

        input:checked + .slider { background-color: var(--primary); }
        input:checked + .slider:before { transform: translateX(16px); }

        .btn-submit {
            width: 100%;
            padding: 14px;
            background: linear-gradient(135deg, #10b981 0%, #059669 100%);
            color: white;
            border: none;
            border-radius: 14px;
            font-size: 15px;
            font-weight: 600;
            cursor: pointer;
            box-shadow: 0 4px 12px rgba(16, 185, 129, 0.25);
            transition: transform 0.15s ease, box-shadow 0.2s ease;
        }

        .btn-submit:hover {
            transform: translateY(-1px);
            box-shadow: 0 6px 16px rgba(16, 185, 129, 0.35);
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

        /* ผลลัพธ์ใบเสร็จ */
        .receipt {
            margin-top: 28px;
            padding-top: 24px;
            border-top: 2px dashed var(--border);
        }

        .receipt-header {
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 14px;
        }

        .receipt-title {
            font-size: 14px;
            font-weight: 600;
            color: var(--text-main);
        }

        .btn-copy {
            background: #f1f5f9;
            border: 1px solid var(--border);
            color: var(--text-main);
            padding: 6px 12px;
            border-radius: 8px;
            font-size: 12px;
            font-weight: 500;
            cursor: pointer;
            transition: all 0.2s;
        }

        .btn-copy:hover {
            background: #e2e8f0;
        }

        .summary-box {
            background: #f8fafc;
            border-radius: 14px;
            padding: 14px 16px;
            margin-bottom: 16px;
        }

        .summary-row {
            display: flex;
            justify-content: space-between;
            font-size: 13.5px;
            color: var(--text-muted);
            margin-bottom: 6px;
        }

        .summary-row.total {
            font-size: 16px;
            font-weight: 700;
            color: var(--text-main);
            margin-top: 10px;
            padding-top: 10px;
            border-top: 1px solid var(--border);
            margin-bottom: 0;
        }

        .winner-card {
            background: linear-gradient(135deg, #fef3c7 0%, #fde68a 100%);
            border: 1px solid #fcd34d;
            border-radius: 14px;
            padding: 18px;
            text-align: center;
            margin-bottom: 16px;
        }

        .winner-label {
            font-size: 12.5px;
            color: #92400e;
            font-weight: 500;
        }

        .winner-name {
            font-size: 24px;
            font-weight: 700;
            color: #78350f;
            margin: 4px 0;
        }

        .winner-sub {
            font-size: 13px;
            color: #92400e;
        }

        .per-person-card {
            background: var(--primary-light);
            border: 1px solid #a7f3d0;
            border-radius: 14px;
            padding: 14px;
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

        .friend-item:last-child { margin-bottom: 0; }
        .friend-name { font-weight: 500; }
        .friend-note { font-size: 11.5px; color: var(--text-muted); margin-left: 6px; }
        .friend-amount { font-weight: 600; color: var(--primary-hover); }

        .hidden { display: none !important; }
        /* Responsive สำหรับมือถือและหน้าจอขนาดเล็ก */
        @media (max-width: 520px) {
            body {
                padding: 16px 10px;
            }

            .container {
                padding: 20px 16px;
                border-radius: 18px;
            }

            .header h1 {
                font-size: 22px;
            }

            .header p {
                font-size: 12.5px;
            }

            /* เปลี่ยนแถบ 4 โหมด เป็น 2x2 บนมือถือ กดง่ายขึ้น */
            .mode-tabs {
                grid-template-columns: repeat(2, 1fr);
                gap: 6px;
            }

            .tab-btn {
                flex-direction: row;
                justify-content: center;
                padding: 10px 8px;
                font-size: 13px;
                gap: 6px;
            }

            .toggles-box {
                grid-template-columns: 1fr;
            }

            .receipt-header {
                flex-direction: column;
                align-items: flex-start;
                gap: 8px;
            }

            .btn-copy {
                width: 100%;
                text-align: center;
            }

            .winner-name {
                font-size: 20px;
            }

            .friend-item {
                flex-wrap: wrap;
                gap: 4px;
            }
        }
    </style>
</head>
<body>
<div class="container">
    <div class="header">
        <span class="badge">✨ BillMate v2.0</span>
        <h1>ระบบหารค่าอาหารอัจฉริยะ</h1>
        <p>เลือกโหมดที่ตรงกับมื้ออาหารของคุณ คำนวณแม่นยำไม่พลาด</p>
    </div>

    <!-- แถบเลือกโหมด -->
    <div class="mode-tabs">
        <button type="button" class="tab-btn {% if mode == 'equal' %}active{% endif %}" onclick="switchMode('equal')">
            <span class="icon">⚖️</span>
            <span>หารเท่า</span>
        </button>
        <button type="button" class="tab-btn {% if mode == 'custom' %}active{% endif %}" onclick="switchMode('custom')">
            <span class="icon">🍽️</span>
            <span>แยกเมนู</span>
        </button>
        <button type="button" class="tab-btn {% if mode == 'lucky' %}active{% endif %}" onclick="switchMode('lucky')">
            <span class="icon">🎲</span>
            <span>สุ่มคนจ่าย</span>
        </button>
        <button type="button" class="tab-btn {% if mode == 'ratio' %}active{% endif %}" onclick="switchMode('ratio')">
            <span class="icon">📊</span>
            <span>ตามสัดส่วน</span>
        </button>
    </div>

    <form method="POST">
        <input type="hidden" name="mode" id="modeInput" value="{{ mode }}">

        <div class="mode-hint" id="modeHint"></div>

        <!-- ช่องรายชื่อเพื่อน (เปลี่ยนคำอธิบายตามโหมด) -->
        <div class="form-group">
            <label class="title-label" id="friendsLabel">รายชื่อเพื่อน</label>
            <input type="text" name="friends" id="friendsInput" placeholder="เช่น นนท์, มายด์, เตย, บอส" value="{{ friends_input }}" required>
        </div>

        <!-- ช่องรายการอาหาร -->
        <div class="form-group">
            <label class="title-label" id="itemsLabel">รายการอาหารและราคา</label>
            <textarea name="items" id="itemsInput" rows="4" placeholder="หมูกระทะ=500&#10;น้ำอัดลม=80&#10;เฟรนช์ฟรายส์=120" required>{{ items_input }}</textarea>
        </div>

        <!-- ตัวเลือกเสริมเฉพาะโหมดสุ่มคนจ่าย -->
        <div class="form-group {% if mode != 'lucky' %}hidden{% endif %}" id="luckyOptionBox">
            <label class="title-label">รูปแบบการสุ่ม</label>
            <select name="lucky_type">
                <option value="remainder" {% if lucky_type == 'remainder' %}selected{% endif %}>สุ่มคนจ่ายเศษสตางค์/ส่วนเกิน (ที่เหลือหารเท่ากัน)</option>
                <option value="all" {% if lucky_type == 'all' %}selected{% endif %}>สุ่มผู้โชคดีเลี้ยงทั้งโต๊ะ!</option>
            </select>
        </div>

        <!-- สวิตช์ SC / VAT -->
        <div class="toggles-box">
            <label class="toggle-card" for="sc">
                <span class="toggle-label">Service 10%</span>
                <span class="switch">
                    <input type="checkbox" name="service_charge" id="sc" {% if sc_checked %}checked{% endif %}>
                    <span class="slider"></span>
                </span>
            </label>
            <label class="toggle-card" for="vat">
                <span class="toggle-label">VAT 7%</span>
                <span class="switch">
                    <input type="checkbox" name="vat" id="vat" {% if vat_checked %}checked{% endif %}>
                    <span class="slider"></span>
                </span>
            </label>
        </div>

        <button type="submit" class="btn-submit" id="submitBtn">คำนวณยอดเงิน</button>
    </form>

    {% if error %}
        <div class="error-box">⚠️ {{ error }}</div>
    {% endif %}

    {% if result %}
        <div class="receipt">
            <div class="receipt-header">
                <span class="receipt-title">🧾 สรุปรายละเอียดบิล ({{ result.mode_name }})</span>
                <button type="button" class="btn-copy" onclick="copySummary()">📋 คัดลอกส่ง LINE</button>
            </div>

            {% if result.lucky_winner %}
                <div class="winner-card">
                    <div class="winner-label">{{ result.lucky_title }}</div>
                    <div class="winner-name">🎉 {{ result.lucky_winner }}</div>
                    <div class="winner-sub">{{ result.lucky_desc }}</div>
                </div>
            {% endif %}

            <div class="summary-box">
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
            </div>

            <div class="per-person-card">
                {% for row in result.breakdown %}
                    <div class="friend-item">
                        <div>
                            <span class="friend-name">{{ row.name }}</span>
                            {% if row.note %}<span class="friend-note">({{ row.note }})</span>{% endif %}
                        </div>
                        <span class="friend-amount">{{ "%.2f"|format(row.amount) }} ฿</span>
                    </div>
                {% endfor %}
            </div>

            <!-- ข้อความซ่อนไว้สำหรับกดปุ่มคัดลอก -->
            <textarea id="copyText" class="hidden">{{ result.copy_text }}</textarea>
        </div>
    {% endif %}
</div>

<script>
    const modeConfig = {
        equal: {
            hint: "💡 <b>โหมดหารเท่า:</b> เหมาะกับมื้อที่กินด้วยกันทุกอย่าง เช่น หมูกระทะ บุฟเฟต์ หารเฉลี่ยเท่ากันทุกคน",
            friendsLabel: "รายชื่อเพื่อน (คั่นด้วยเครื่องหมาย , )",
            friendsPlaceholder: "เช่น นนท์, มายด์, เตย, บอส",
            itemsLabel: "รายการอาหารและราคา (ชื่อเมนู=ราคา)",
            itemsPlaceholder: "หมูกระทะ=599\\nน้ำอัดลม=80\\nไอศกรีม=120",
            btnText: "คำนวณยอดหารเท่า"
        },
        custom: {
            hint: "💡 <b>โหมดแยกเมนู:</b> ระบุชื่อคนกินในวงเล็บหลังราคาได้ เช่น <code>สเต๊กเนื้อ=250 (นนท์, บอส)</code> ถ้าไม่ใส่วงเล็บจะหารทุกคน",
            friendsLabel: "รายชื่อเพื่อนทั้งหมด (คั่นด้วยเครื่องหมาย , )",
            friendsPlaceholder: "เช่น นนท์, มายด์, เตย, บอส",
            itemsLabel: "รายการอาหาร (ชื่อเมนู=ราคา (คนกิน))",
            itemsPlaceholder: "สเต๊กเนื้อ=300 (นนท์, บอส)\\nสลัดผัก=150 (มายด์, เตย)\\nน้ำเปล่า=60",
            btnText: "คำนวณยอดแยกเมนู"
        },
        lucky: {
            hint: "💡 <b>โหมดสุ่มคนจ่าย:</b> ใช้ระบบสุ่มจาก Python เพื่อหาผู้โชคดีจ่ายเศษสตางค์ หรือรับจบทั้งโต๊ะ!",
            friendsLabel: "รายชื่อผู้ร่วมชะตากรรม (คั่นด้วยเครื่องหมาย , )",
            friendsPlaceholder: "เช่น นนท์, มายด์, เตย, บอส",
            itemsLabel: "รายการอาหารและราคา (ชื่อเมนู=ราคา)",
            itemsPlaceholder: "ชาบู=899\\nน้ำรีฟิล=156",
            btnText: "🎲 กดสุ่มผู้โชคดีและคำนวณ"
        },
        ratio: {
            hint: "💡 <b>โหมดตามสัดส่วน:</b> กำหนดน้ำหนักการจ่ายหลังชื่อเพื่อน เช่น <code>นนท์=2</code> จะจ่ายเป็น 2 เท่าของคนที่ใส่ <code>=1</code>",
            friendsLabel: "รายชื่อและสัดส่วน (ชื่อ=ตัวเลขสัดส่วน)",
            friendsPlaceholder: "เช่น นนท์=2, มายด์=1, เตย=1",
            itemsLabel: "รายการอาหารและราคา (ชื่อเมนู=ราคา)",
            itemsPlaceholder: "อาหารทะเล=1200\\nเครื่องดื่ม=200",
            btnText: "คำนวณยอดตามสัดส่วน"
        }
    };

    function switchMode(mode) {
        document.getElementById('modeInput').value = mode;
        const btns = document.querySelectorAll('.tab-btn');
        const modes = ['equal', 'custom', 'lucky', 'ratio'];
        btns.forEach((btn, idx) => {
            btn.classList.toggle('active', modes[idx] === mode);
        });

        const cfg = modeConfig[mode];
        document.getElementById('modeHint').innerHTML = cfg.hint;
        document.getElementById('friendsLabel').innerText = cfg.friendsLabel;
        document.getElementById('friendsInput').placeholder = cfg.friendsPlaceholder;
        document.getElementById('itemsLabel').innerText = cfg.itemsLabel;
        document.getElementById('itemsInput').placeholder = cfg.itemsPlaceholder;
        document.getElementById('submitBtn').innerText = cfg.btnText;

        const luckyBox = document.getElementById('luckyOptionBox');
        if (mode === 'lucky') {
            luckyBox.classList.remove('hidden');
        } else {
            luckyBox.classList.add('hidden');
        }
    }

    function copySummary() {
        const text = document.getElementById('copyText').value;
        navigator.clipboard.writeText(text).then(() => {
            const btn = document.querySelector('.btn-copy');
            const oldText = btn.innerText;
            btn.innerText = '✅ คัดลอกแล้ว!';
            setTimeout(() => btn.innerText = oldText, 2000);
        });
    }

    // โหลดคำอธิบายของโหมดปัจจุบันตอนเปิดหน้า
    switchMode(document.getElementById('modeInput').value);
</script>
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def index():
    error = None
    result = None
    mode = request.form.get("mode", "equal")
    friends_input = ""
    items_input = ""
    sc_checked = False
    vat_checked = False
    lucky_type = "remainder"

    if request.method == "POST":
        friends_input = request.form.get("friends", "")
        items_input = request.form.get("items", "")
        sc_checked = "service_charge" in request.form
        vat_checked = "vat" in request.form
        lucky_type = request.form.get("lucky_type", "remainder")

        # 1. แปลงรายชื่อเพื่อน (รองรับทั้งโหมดทั่วไปและโหมดสัดส่วน)
        friend_list = []
        ratios = {}

        for raw in friends_input.split(","):
            entry = raw.strip()
            if not entry:
                continue
            if mode == "ratio":
                if "=" not in entry:
                    error = f"โหมดตามสัดส่วน ต้องระบุตัวเลขหลังชื่อ เช่น '{entry}=1'"
                    break
                name_part, weight_part = entry.split("=", 1)
                name_clean = name_part.strip()
                try:
                    w = float(weight_part.strip())
                    if w <= 0:
                        error = f"สัดส่วนของ '{name_clean}' ต้องมากกว่า 0"
                        break
                    friend_list.append(name_clean)
                    ratios[name_clean] = w
                except ValueError:
                    error = f"สัดส่วนของ '{name_clean}' ไม่ใช่ตัวเลขที่ถูกต้อง"
                    break
            else:
                friend_list.append(entry)

        if not error and len(friend_list) == 0:
            error = "กรุณากรอกรายชื่อเพื่อนอย่างน้อย 1 คน"

        # 2. อ่านรายการอาหาร
        if not error:
            subtotal = 0.0
            custom_totals = {name: 0.0 for name in friend_list}
            lines = items_input.strip().split("\n")

            for line in lines:
                line = line.strip()
                if not line:
                    continue
                if "=" not in line:
                    error = f"รูปแบบรายการ '{line}' ไม่ถูกต้อง (ต้องมีเครื่องหมาย = คั่น)"
                    break

                item_name, rest = line.split("=", 1)
                item_name = item_name.strip()
                rest = rest.strip()

                if not item_name:
                    error = "พบรายการที่ไม่ได้ระบุชื่ออาหาร"
                    break

                # แยกคนกินในวงเล็บ (ถ้ามี) สำหรับโหมดแยกเมนู
                eaters = friend_list
                price_str = rest
                if mode == "custom" and "(" in rest and ")" in rest:
                    price_str = rest.split("(", 1)[0].strip()
                    inside = rest.split("(", 1)[1].split(")", 1)[0]
                    specified = [x.strip() for x in inside.split(",") if x.strip()]
                    # เช็กว่าชื่อที่ระบุมีอยู่ในรายชื่อเพื่อนหรือไม่
                    valid_eaters = [x for x in specified if x in friend_list]
                    if len(valid_eaters) == 0:
                        error = f"ไม่พบชื่อคนกินในเมนู '{item_name}' ที่ตรงกับรายชื่อเพื่อน"
                        break
                    eaters = valid_eaters

                try:
                    price = float(price_str)
                    if price <= 0:
                        error = f"ราคาของ '{item_name}' ต้องมากกว่า 0 บาท"
                        break
                    subtotal += price

                    if mode == "custom":
                        share = price / len(eaters)
                        for p in eaters:
                            custom_totals[p] += share
                except ValueError:
                    error = f"ราคาของ '{item_name}' ({price_str}) ไม่ใช่ตัวเลขที่ถูกต้อง"
                    break

            # 3. คำนวณ SC, VAT และผลลัพธ์ตามแต่ละโหมด
            if not error:
                sc_rate = 0.10 if sc_checked else 0.0
                vat_rate = 0.07 if vat_checked else 0.0

                sc_amount = subtotal * sc_rate
                vat_amount = (subtotal + sc_amount) * vat_rate
                grand_total = subtotal + sc_amount + vat_amount
                multiplier = (1 + sc_rate) * (1 + vat_rate)

                breakdown = []
                lucky_winner = None
                lucky_title = ""
                lucky_desc = ""
                mode_names = {
                    "equal": "หารเท่า",
                    "custom": "แยกเมนู",
                    "lucky": "สุ่มคนจ่าย",
                    "ratio": "ตามสัดส่วน"
                }

                if mode == "equal":
                    per_person = grand_total / len(friend_list)
                    for name in friend_list:
                        breakdown.append({"name": name, "amount": per_person, "note": ""})

                elif mode == "custom":
                    for name in friend_list:
                        final_amt = custom_totals[name] * multiplier
                        breakdown.append({"name": name, "amount": final_amt, "note": "ตามเมนูที่กิน"})

                elif mode == "ratio":
                    total_weight = sum(ratios.values())
                    for name in friend_list:
                        amt = grand_total * (ratios[name] / total_weight)
                        note_str = f"สัดส่วน {ratios[name]:g}"
                        breakdown.append({"name": name, "amount": amt, "note": note_str})

                elif mode == "lucky":
                    lucky_winner = random.choice(friend_list)
                    if lucky_type == "all":
                        lucky_title = "ผู้โชคดีเลี้ยงมื้อนี้ทั้งโต๊ะ!"
                        lucky_desc = f"รับจบยอด {grand_total:,.2f} บาท คนอื่นกินฟรีครับ!"
                        for name in friend_list:
                            amt = grand_total if name == lucky_winner else 0.0
                            note = "เจ้ามือ" if name == lucky_winner else "กินฟรี"
                            breakdown.append({"name": name, "amount": amt, "note": note})
                    else:
                        base_share = math.floor(grand_total / len(friend_list))
                        remainder = grand_total - (base_share * len(friend_list))
                        lucky_title = "ผู้โชคดีรับจ่ายเศษส่วนเกิน!"
                        lucky_desc = f"คนอื่นจ่าย {base_share:,.2f} ฿ • {lucky_winner} ช่วยจ่ายเศษเพิ่ม {remainder:,.2f} ฿"
                        for name in friend_list:
                            if name == lucky_winner:
                                breakdown.append({"name": name, "amount": base_share + remainder, "note": f"+เศษ {remainder:.2f} ฿"})
                            else:
                                breakdown.append({"name": name, "amount": base_share, "note": ""})

                # สร้างข้อความสำหรับปุ่มคัดลอกส่ง LINE
                copy_lines = [
                    f"🧾 สรุปค่าอาหาร ({mode_names[mode]})",
                    f"ยอดสุทธิรวม: {grand_total:,.2f} บาท",
                    "------------------"
                ]
                for row in breakdown:
                    copy_lines.append(f"• {row['name']}: {row['amount']:,.2f} บาท")
                copy_text = "\n".join(copy_lines)

                result = {
                    "mode_name": mode_names[mode],
                    "subtotal": subtotal,
                    "sc_amount": sc_amount,
                    "vat_amount": vat_amount,
                    "grand_total": grand_total,
                    "breakdown": breakdown,
                    "lucky_winner": lucky_winner,
                    "lucky_title": lucky_title,
                    "lucky_desc": lucky_desc,
                    "copy_text": copy_text
                }

    return render_template_string(
        HTML_TEMPLATE,
        mode=mode,
        error=error,
        result=result,
        friends_input=friends_input,
        items_input=items_input,
        sc_checked=sc_checked,
        vat_checked=vat_checked,
        lucky_type=lucky_type
    )

if __name__ == "__main__":
    app.run(debug=True)
