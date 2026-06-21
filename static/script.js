// 找到页面上的按钮和结果区域
const btn = document.getElementById("open-btn");
const resultDiv = document.getElementById("result");

// 给按钮绑定"点击"事件
btn.addEventListener("click", async () => {
    // 点击后先显示"开箱中"
    resultDiv.innerHTML = "开箱中...";

    // 向后端的 /open 接口发请求,拿回抽中的武器
    const response = await fetch("/open");
    const weapon = await response.json();

    // 把武器信息显示出来,用稀有度颜色做边框
    resultDiv.innerHTML = `
        <div class="weapon-card" style="border-color: ${weapon.color}">
            <img src="${weapon.img}" alt="${weapon.name}">
            <h2 style="color: ${weapon.color}">${weapon.name}</h2>
            <p>稀有度:${weapon.rarity}</p>
        </div>
    `;
});