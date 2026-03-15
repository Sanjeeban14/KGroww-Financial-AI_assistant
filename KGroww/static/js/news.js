async function loadNews() {

let loader = document.getElementById("loader")
let dashboard = document.getElementById("dashboard")

try{

let res = await fetch("/api/news")

let result = await res.json()

let newsDiv = document.getElementById("news")

let html = ""

html += `<h3>Market Sentiment: ${result.market_sentiment}</h3><hr>`

result.data.forEach(n => {

let color = "black"

if(n.sentiment === "POSITIVE") color = "green"
if(n.sentiment === "NEGATIVE") color = "red"

html += `
<div>
<b>${n.headline}</b><br>
<span style="color:${color}">
Sentiment: ${n.sentiment}
</span><br>
Confidence: ${n.score.toFixed(2)}
<hr>
</div>
`

})

newsDiv.innerHTML = html

loader.style.display = "none"
dashboard.style.display = "block"

}catch(err){

loader.innerHTML = "Failed to load market data"

}

}

loadNews()