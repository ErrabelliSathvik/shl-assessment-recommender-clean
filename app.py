<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>SHL Assessment Recommender</title>

<style>
body{
    margin:0;
    font-family:Arial,Helvetica,sans-serif;
    background:#f5f7fb;
}

header{
    background:#2d6cdf;
    color:white;
    padding:18px;
    text-align:center;
    font-size:28px;
    font-weight:bold;
}

.container{
    width:90%;
    max-width:900px;
    margin:30px auto;
}

.chat-box{
    background:white;
    border-radius:10px;
    padding:20px;
    height:500px;
    overflow-y:auto;
    box-shadow:0 2px 10px rgba(0,0,0,.15);
}

.message{
    margin-bottom:18px;
}

.user{
    text-align:right;
}

.user span{
    background:#2d6cdf;
    color:white;
    display:inline-block;
    padding:12px;
    border-radius:10px;
}

.bot span{
    background:#ececec;
    display:inline-block;
    padding:12px;
    border-radius:10px;
}

.input-area{
    display:flex;
    margin-top:20px;
}

textarea{
    flex:1;
    resize:none;
    padding:12px;
    font-size:16px;
    border-radius:8px;
    border:1px solid #ccc;
}

button{
    margin-left:10px;
    width:140px;
    border:none;
    border-radius:8px;
    background:#2d6cdf;
    color:white;
    font-size:18px;
    cursor:pointer;
}

button:hover{
    background:#154db5;
}

.loading{
    color:gray;
    font-style:italic;
}
</style>

</head>

<body>

<header>
SHL Assessment Recommendation Chatbot
</header>

<div class="container">

<div id="chat" class="chat-box">

<div class="message bot">
<span>
👋 Hello!<br><br>

Tell me what kind of assessment you need.

Examples:

• Java Developer (Freshers)

• Python Backend Engineer

• Sales Executive

• Customer Support

• Leadership Assessment

</span>
</div>

</div>

<div class="input-area">

<textarea
id="message"
rows="3"
placeholder="Example: Need a Java assessment for hiring freshers..."></textarea>

<button onclick="sendMessage()">
Send
</button>

</div>

</div>

<script>

async function sendMessage(){

const input=document.getElementById("message");

const text=input.value.trim();

if(text==="") return;

const chat=document.getElementById("chat");

chat.innerHTML+=`
<div class="message user">
<span>${text}</span>
</div>
`;

input.value="";

chat.innerHTML+=`
<div class="message bot" id="loading">
<span class="loading">
Thinking...
</span>
</div>
`;

chat.scrollTop=chat.scrollHeight;

try{

const response=await fetch("/chat",{

method:"POST",

headers:{
"Content-Type":"application/json"
},

body:JSON.stringify({

messages:[
{
role:"user",
content:text
}
]

})

});

const data=await response.json();

document.getElementById("loading").remove();

let html=`<b>Assistant:</b><br><br>${data.reply}`;

if(data.recommendations.length){

html+="<br><br><b>Recommended Assessments</b><br><br>";

data.recommendations.forEach(item=>{

html+=`
<b>${item.name}</b><br>

${item.test_type}<br>

<a href="${item.url}" target="_blank">
${item.url}
</a><br><br>
`;

});

}

chat.innerHTML+=`
<div class="message bot">
<span>${html}</span>
</div>
`;

chat.scrollTop=chat.scrollHeight;

}

catch(err){

document.getElementById("loading").remove();

chat.innerHTML+=`
<div class="message bot">
<span>
Server Error.
</span>
</div>
`;

}

}

</script>

</body>
</html>