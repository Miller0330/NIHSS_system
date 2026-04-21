<!DOCTYPE html>
<html lang="zh-Hant">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>NIHSS 評估系統</title>
    <style>
        /* 簡單的排版，讓你先專注在功能上 */
        body { font-family: sans-serif; margin: 2rem; }
        .item { margin-bottom: 1rem; padding: 1rem; border: 1px solid #ccc; border-radius: 8px; }
        .item label { font-weight: bold; display: block; margin-bottom: 0.5rem; }
        select { font-size: 1rem; padding: 0.25rem; }
        button { font-size: 1.2rem; padding: 0.5rem 1rem; margin-top: 1rem; }
        #result-display { margin-top: 1rem; font-size: 1.5rem; font-weight: bold; color: blue; }
    </style>
</head>
<body>

    <h1>NIHSS 評估系統</h1>
    <p>請依序評估以下 13 個項目，系統將自動計算總分。</p>

    <form id="nihss-form">
        
        <div class="item">
            <label for="item-1a">1a. 意識程度 (Level of Consciousness)</label>
            <select id="item-1a" data-item="1a">
                <option value="0">0: 清醒，反應敏捷</option>
                <option value="1">1: 嗜睡，但輕微刺激可喚醒</option>
                <option value="2">2: 昏睡，需強烈或疼痛刺激</option>
                <option value="3">3: 昏迷，對刺激無反應</option>
            </select>
        </div>

        <div class="item">
            <label for="item-1b">1b. 意識程度：回答問題 (LOC Questions)</label>
            <select id="item-1b" data-item="1b">
                <option value="0">0: 兩題都答對</option>
                <option value="1">1: 答對一題</option>
                <option value="2">2: 兩題都答錯或無法回答</option>
            </select>
        </div>

        <div class="item">
            <label for="item-1c">1c. 意識程度：執行指令 (LOC Commands)</label>
            <select id="item-1c" data-item="1c">
                <option value="0">0: 兩項都執行正確 (睜閉眼、握拳)</option>
                <option value="1">1: 僅執行一項</option>
                <option value="2">2: 兩項都無法執行</option>
            </select>
        </div>

        <div class="item">
            <label for="item-2">2. 最佳凝視 (Best Gaze)</label>
            <select id="item-2" data-item="2">
                <option value="0">0: 正常</option>
                <option value="1">1: 單眼或雙眼有部分凝視麻痺</option>
                <option value="2">2: 凝視完全麻痺，或無法克服的凝視偏向</option>
            </select>
        </div>

        <div class="item">
            <label for="item-3">3. 視野 (Visual Fields)</label>
            <select id="item-3" data-item="3">
                <option value="0">0: 無視野缺損</option>
                <option value="1">1: 部分偏盲 (單象限或半象限)</option>
                <option value="2">2: 完全偏盲</option>
                <option value="3">3: 雙眼全盲 (無光感)</option>
            </select>
        </div>

        <div class="item">
            <label for="item-4">4. 臉部麻痺 (Facial Palsy)</label>
            <select id="item-4" data-item="4">
                <option value="0">0: 正常，對稱</option>
                <option value="1">1: 輕微麻痺 (鼻唇溝變平、微笑不對稱)</option>
                <option value="2">2: 部分麻痺 (下半臉完全或接近完全麻痺)</option>
                <option value="3">3: 完全麻痺 (單側上下臉均無動作)</option>
            </select>
        </div>

        <div class="item">
            <label for="item-5a">5a. 左上肢運動 (Motor Arm - Left)</label>
            <select id="item-5a" data-item="5a">
                <option value="0">0: 10秒內無下垂</option>
                <option value="1">1: 10秒內有下垂，但未觸及床面</option>
                <option value="2">2: 可抬起但無法維持，或10秒內觸及床面</option>
                <option value="3">3: 可抗地心引力，但無法抬起至90度</option>
                <option value="4">4: 無自主運動</option>
            </select>
        </div>
        <div class="item">
            <label for="item-5b">5b. 右上肢運動 (Motor Arm - Right)</label>
            <select id="item-5b" data-item="5b">
                <option value="0">0: 10秒內無下垂</option>
                <option value="1">1: 10秒內有下垂，但未觸及床面</option>
                <option value="2">2: 可抬起但無法維持，或10秒內觸及床面</option>
                <option value="3">3: 可抗地心引力，但無法抬起至90度</option>
                <option value="4">4: 無自主運動</option>
            </select>
        </div>

        <div class="item">
            <label for="item-6a">6a. 左下肢運動 (Motor Leg - Left)</label>
            <select id="item-6a" data-item="6a">
                <option value="0">0: 5秒內無下垂 (抬高30度)</option>
                <option value="1">1: 5秒內有下垂，但未觸及床面</option>
                <option value="2">2: 可抬起但無法維持，或5秒內觸及床面</option>
                <option value="3">3: 可抗地心引力，但無法抬起至30度</option>
                <option value="4">4: 無自主運動</option>
            </select>
        </div>
        <div class="item">
            <label for="item-6b">6b. 右下肢運動 (Motor Leg - Right)</label>
            <select id="item-6b" data-item="6b">
                <option value="0">0: 5秒內無下垂 (抬高30度)</option>
                <option value="1">1: 5秒內有下垂，但未觸及床面</option>
                <option value="2">2: 可抬起但無法維持，或5秒內觸及床面</option>
                <option value="3">3: 可抗地心引力，但無法抬起至30度</option>
                <option value="4">4: 無自主運動</option>
            </select>
        </div>

        <div class="item">
            <label for="item-7">7. 肢體共濟失調 (Limb Ataxia)</label>
            <select id="item-7" data-item="7">
                <option value="0">0: 無共濟失調</option>
                <option value="1">1: 單一肢體有共濟失調</option>
                <option value="2">2: 兩個或以上肢體有共濟失調</option>
            </select>
        </div>

        <div class="item">
            <label for="item-8">8. 感覺 (Sensory)</label>
            <select id="item-8" data-item="8">
                <option value="0">0: 正常，無感覺喪失</option>
                <option value="1">1: 輕度至中度感覺喪失 (感覺遲鈍，但能感覺到)</option>
                <option value="2">2: 嚴重感覺喪失 (幾乎無感覺或完全喪失)</option>
            </select>
        </div>

        <div class="item">
            <label for="item-9">9. 最佳語言/失語症 (Best Language / Aphasia)</label>
            <select id="item-9" data-item="9">
                <option value="0">0: 正常，無失語症</option>
                <option value="1">1: 輕度至中度失語症 (可溝通，但流暢度、理解力或命名能力下降)</option>
                <option value="2">2: 嚴重失語症 (溝通困難，聽者需費力猜測)</option>
                <option value="3">3: 完全性失語症/全啞 (無法溝通或無有效語言)</option>
            </select>
        </div>

        <div class="item">
            <label for="item-10">10. 構音障礙 (Dysarthria)</label>
            <select id="item-10" data-item="10">
                <option value="0">0: 正常</option>
                <option value="1">1: 輕度至中度 (發音不清晰，但尚可理解)</option>
                <option value="2">2: 嚴重 (發音含糊不清，無法理解) 或 運動不能 (Anarthria)</option>
            </select>
        </div>

        <div class="item">
            <label for="item-11">11. 忽略/半側空間忽略 (Neglect)</label>
            <select id="item-11" data-item="11">
                <option value="0">0: 無忽略</option>
                <option value="1">1: 輕度忽略 (單一感官刺激時有忽略，如視覺、觸覺或聽覺)</option>
                <option value="2">2: 嚴重忽略 (雙重刺激或單一刺激時均有忽略，或半側空間忽略)</option>
            </select>
        </div>

        <button type="submit">計算總分</button>
    </form>

    <div id="result-display"></div>


    <script>
        // 1. 找到那個 ID 為 'nihss-form' 的表單
        document.getElementById('nihss-form').addEventListener('submit', function(event) {
            
            // 2. 防止表單用傳統方式提交 (這會導致頁面刷新，我們不要)
            event.preventDefault();

            // 3. 準備一個空物件來裝分數
            const scores = {};

            // 4. 找到表單中所有的 <select> 元素
            const allSelects = document.querySelectorAll('#nihss-form select');

            // 5. 遍歷所有的 <select>，把分數裝進 scores 物件
            allSelects.forEach(select => {
                const itemKey = select.dataset.item; // 取得 data-item 屬性 (例如: '1a')
                const itemValue = select.value;     // 取得選中的分數 (例如: '3')
                scores[itemKey] = itemValue;
            });
            
            // 6. 把 scores 物件打包成你的 app.py 指定的格式: {'scores': {...}}
            const dataToSend = {
                scores: scores
            };

            // 7. 使用 fetch API 把 dataToSend 用 POST 方法發送到 '/calculate'
            fetch('/calculate', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify(dataToSend) // 轉換成 JSON 字串
            })
            .then(response => response.json()) // 把回傳的 JSON 字串轉回物件
            .then(data => {
                // 8. 收到來自 app.py 的回傳資料 (data)
                console.log('Success:', data);
                
                // 9. 把總分顯示在畫面上
                const resultDiv = document.getElementById('result-display');
                if (data.success) {
                    resultDiv.innerText = `NIHSS 總分為: ${data.total_score}`;
                    resultDiv.style.color = 'blue';
                } else {
                    resultDiv.innerText = `計算錯誤: ${data.message}`;
                    resultDiv.style.color = 'red';
                }
            })
            .catch(error => {
                // 處理網路連線或伺服器錯誤
                console.error('Error:', error);
                const resultDiv = document.getElementById('result-display');
                resultDiv.innerText = '計算失敗，請檢查網路或伺服器狀態。';
                resultDiv.style.color = 'red';
            });
        });
    </script>
</body>
</html>