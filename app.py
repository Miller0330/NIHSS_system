from flask import Flask, render_template, request, jsonify, Response, send_file
import cv2
import mediapipe as mp
import numpy as np
import os
from weasyprint import HTML

app = Flask(__name__)

# --- NIHSS 項目名稱對照表 (用於 PDF 表格顯示) ---
NIHSS_ITEMS = {
    "1a": "意識程度",
    "1b": "意識程度 - 回答問題",
    "1c": "意識程度 - 執行指令",
    "2": "眼球運動",
    "3": "視野",
    "4": "面部肌肉",
    "5a": "左上肢運動",
    "5b": "右上肢運動",
    "6a": "左下肢運動",
    "6b": "右下肢運動",
    "7": "肢體運動失調",
    "8": "感覺功能",
    "9": "語言功能",
    "10": "構音障礙",
    "11": "半側空間忽略"
}

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/calculate', methods=['POST'])
def calculate():
    data = request.get_json()
    scores = data.get('scores', {})
    try:
        total_score = sum(int(v) for v in scores.values())
        return jsonify({'success': True, 'total_score': total_score})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)})

@app.route('/export_pdf', methods=['POST'])
def export_pdf():
    data = request.get_json()
    
    patient_name = data.get('patient_name', '未填寫')
    patient_id = data.get('patient_id', '未填寫')
    total_score = data.get('total_score', 0)
    scores = data.get('scores', {})
    screenshots = data.get('screenshots', []) 
    baselines = data.get('baselines', {}) # 🌟 取得前端傳來的基準照片

    # 判斷中風嚴重程度
    severity = "無中風症狀"
    if 1 <= total_score <= 4: severity = "輕微中風 (Mild)"
    elif 5 <= total_score <= 15: severity = "中度中風 (Moderate)"
    elif 16 <= total_score <= 20: severity = "中重度中風 (Moderate-Severe)"
    elif total_score > 20: severity = "重度中風 (Severe)"

    # 動態生成表格列 HTML
    table_rows = ""
    for item_id, item_name in NIHSS_ITEMS.items():
        score = scores.get(item_id, "N/A")
        table_rows += f"<tr><td>{item_id}</td><td>{item_name}</td><td>{score} 分</td></tr>"

    # 🌟 生成基準照片 HTML (Baseline Reference)
    baseline_html = ""
    if any(baselines.values()):
        baseline_html = "<h2>📸 基準狀態紀錄</h2><div class='evidence-grid' style='grid-template-columns: repeat(3, 1fr);'>"
        labels = [
            ('center', '正對鏡頭 (面部基準)'), 
            ('up', '眼球向上看'), 
            ('down', '眼球向下看'),
            ('left', '眼球向左看'), 
            ('right', '眼球向右看')
        ]
        for key, label in labels:
            if baselines.get(key):
                baseline_html += f"""
                <div class='evidence-card'>
                    <img src='{baselines[key]}' style='width: 100%; height: 140px; object-fit: cover; border-radius: 4px;'>
                    <p style='font-size: 10pt; font-weight: bold; text-align: center; margin: 8px 0 0 0; color: #1a73e8;'>{label}</p>
                </div>
                """
        baseline_html += "</div><hr style='border: 1px dashed #ccc; margin: 25px 0;'>"

    # 生成異常截圖展示區 HTML (Evidence Section)
    evidence_html = ""
    if screenshots:
        evidence_html = "<h2>⚠️ 異常偵測影像紀錄</h2><div class='evidence-grid'>"
        for i, b64_img in enumerate(screenshots):
            evidence_html += f"""
            <div class='evidence-card'>
                <img src='{b64_img}' style='width: 100%; max-height: 200px; object-fit: contain;'>
                <p style='font-size: 9pt; color: #d93025; font-weight: bold;'>異常狀態擷取 {i+1}</p>
            </div>
            """
        evidence_html += "</div>"

    # 構建完整的 HTML 模板
    html_content = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="UTF-8">
        <style>
            @page {{ size: A4; margin: 20mm; }}
            body {{ font-family: 'Microsoft JhengHei', sans-serif; color: #333; line-height: 1.5; }}
            .header {{ border-bottom: 3px solid #1a73e8; padding-bottom: 10px; margin-bottom: 20px; }}
            h1 {{ color: #1a73e8; margin: 0; }}
            .summary-box {{ border: 2px solid #1a73e8; padding: 20px; border-radius: 10px; text-align: center; margin-bottom: 20px; background-color: #f8fbff; }}
            .score {{ font-size: 36pt; font-weight: bold; color: #d93025; }}
            table {{ width: 100%; border-collapse: collapse; margin-top: 20px; }}
            th {{ background-color: #1a73e8; color: white; padding: 12px; text-align: left; }}
            td {{ padding: 10px; border-bottom: 1px solid #eee; }}
            .evidence-grid {{ display: grid; grid-template-columns: 1fr 1fr; gap: 20px; margin-top: 10px; }}
            .evidence-card {{ border: 1px solid #ddd; padding: 10px; border-radius: 5px; background-color: #fff; }}
            .footer {{ margin-top: 40px; font-size: 9pt; color: #888; text-align: center; border-top: 1px solid #eee; padding-top: 10px; }}
        </style>
    </head>
    <body>
        <div class="header"><h1>NIHSS 智慧評估量表報告</h1></div>
        
        <p><strong>病患姓名：</strong> {patient_name} &nbsp;&nbsp;&nbsp; <strong>病歷/代碼：</strong> {patient_id}</p>
        <p><strong>評估日期：</strong> 2026-04-20 &nbsp;&nbsp;&nbsp; <strong>評估系統：</strong> V2.02 (AI DMS)</p>

        <div class="summary-box">
            <div style="font-size: 14pt;">NIHSS 總分</div>
            <div class="score">{total_score}</div>
            <div style="font-size: 18pt; font-weight: bold;">{severity}</div>
        </div>

        <h2>各項目得分明細</h2>
        <table>
            <thead><tr><th style="width: 15%;">項目編號</th><th style="width: 65%;">評估內容</th><th style="width: 20%;">得分</th></tr></thead>
            <tbody>{table_rows}</tbody>
        </table>

        <div style="page-break-before: always;"></div> {baseline_html}
        {evidence_html}

        <div class="footer">
            本報告由 AI 輔助系統自動生成，僅供臨床參考。診斷應由醫師判定。
        </div>
    </body>
    </html>
    """

    pdf_path = "NIHSS_Final_Report.pdf"
    HTML(string=html_content).write_pdf(pdf_path)
    return send_file(pdf_path, as_attachment=True, download_name="NIHSS_Assessment_Report.pdf")

if __name__ == '__main__':
    print("系統準備就緒，正在啟動中...")
    app.run(debug=True, host='0.0.0.0', port=5000)