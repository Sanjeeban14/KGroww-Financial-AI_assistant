async function uploadPDF(){

let fileInput = document.getElementById("pdfFile")

let file = fileInput.files[0]

let formData = new FormData()

formData.append("file", file)

let res = await fetch("/upload_pdf",{
method:"POST",
body:formData
})

let data = await res.json()

alert(data.message)
}


async function sendMessage(){

let messageInput = document.getElementById("message")
let message = messageInput.value

if(!message) return

let chatbox = document.getElementById("chatbox")

chatbox.innerHTML += `<p><b>You:</b> ${message}</p>`

messageInput.value = ""

let botMsg = document.createElement("p")
botMsg.innerHTML = "<b>Bot:</b> "
chatbox.appendChild(botMsg)

let res = await fetch("/chat",{
method:"POST",
headers:{
"Content-Type":"application/json"
},
body:JSON.stringify({message:message})
})

let reader = res.body.getReader()
let decoder = new TextDecoder()

while(true){

let {done,value} = await reader.read()

if(done) break

botMsg.innerHTML += decoder.decode(value)

}

}
