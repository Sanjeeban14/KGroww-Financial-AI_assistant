async function predictStock(){

let stock=document.getElementById("stockInput").value

let res=await fetch(`/api/predict?stock=${stock}`)

let result=await res.json()

let data=result.data

document.getElementById("predictionResult").innerHTML=`
Current Price: $${data.current_price}<br>
Predicted Price: $${data.predicted_price}<br>
Trend: ${data.trend}
`

drawChart(data.current_price,data.predicted_price)

}


function drawChart(current,predicted){

const ctx=document.getElementById("stockChart")

new Chart(ctx,{
type:"line",
data:{
labels:["Current","Predicted"],
datasets:[{
label:"Price",
data:[current,predicted]
}]
}
})

}