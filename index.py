import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Happy Women's Day",
    page_icon="🌸",
    layout="wide"
)

html_code = """
<!DOCTYPE html>
<html>
<head>

<meta name="viewport" content="width=device-width, initial-scale=1.0">

<style>

/* Theme adaptive colors */

:root {
--bg: linear-gradient(135deg,#ff9a9e,#fad0c4,#fbc2eb);
--text: #111;
--card: rgba(255,255,255,0.85);
}

@media (prefers-color-scheme: dark) {
:root{
--bg: linear-gradient(135deg,#1e1e2f,#2b2b45,#3b2f5e);
--text:#ffffff;
--card: rgba(30,30,40,0.8);
}
}

body{
margin:0;
padding:0;
background:var(--bg);
font-family: 'Segoe UI', sans-serif;
color:var(--text);
overflow-x:hidden;
text-align:center;
}

/* Title */

.title{
font-size:clamp(36px,5vw,64px);
margin-top:60px;
font-weight:700;
animation: glow 2s infinite alternate;
}

@keyframes glow{
from{ text-shadow:0 0 5px rgba(255,255,255,0.5);}
to{ text-shadow:0 0 25px rgba(255,105,180,0.9);}
}

/* Message Card */

.card{
max-width:700px;
margin:auto;
margin-top:40px;
padding:35px;
border-radius:20px;
background:var(--card);
backdrop-filter: blur(10px);
box-shadow:0 15px 40px rgba(0,0,0,0.2);
font-size:clamp(16px,2vw,22px);
}

/* Floating hearts */

.heart{
position:absolute;
width:18px;
height:18px;
background:#ff4d6d;
transform: rotate(45deg);
animation: float 8s infinite;
}

.heart::before,
.heart::after{
content:'';
width:18px;
height:18px;
background:#ff4d6d;
border-radius:50%;
position:absolute;
}

.heart::before{
top:-9px;
}

.heart::after{
left:-9px;
}

@keyframes float{
0%{transform:translateY(0) rotate(45deg);}
100%{transform:translateY(-120vh) rotate(45deg);}
}

/* Balloons */

.balloon{
width:35px;
height:45px;
border-radius:50%;
position:absolute;
background: radial-gradient(circle,#ff4e50,#f9d423);
animation: balloon 12s infinite;
}

@keyframes balloon{
0%{bottom:-100px;}
100%{bottom:120%;}
}

/* Confetti */

.confetti{
position:absolute;
width:6px;
height:10px;
background:#ffcc00;
animation: fall 6s linear infinite;
}

@keyframes fall{
0%{transform:translateY(-10vh) rotate(0);}
100%{transform:translateY(120vh) rotate(360deg);}
}

/* Responsive spacing */

.container{
padding:20px;
}

.footer{
margin-top:60px;
font-size:14px;
opacity:0.8;
}

</style>
</head>

<body>

<div class="container">

<div class="title">
💜 Happy Women's Day 💜
</div>

<div class="card">
Women are the real architects of society.  
<br><br>
Your strength, compassion, courage, and wisdom make the world brighter every day.
<br><br>
🌸 Today we celebrate the power, beauty, and achievements of women everywhere 🌸
</div>

<div class="footer">
Made with ❤️ for Women's Day
</div>

</div>

<script>

/* Floating Hearts */

for(let i=0;i<35;i++){
let heart=document.createElement("div")
heart.className="heart"
heart.style.left=Math.random()*100+"%"
heart.style.animationDuration=(5+Math.random()*5)+"s"
document.body.appendChild(heart)
}

/* Balloons */

for(let i=0;i<15;i++){
let balloon=document.createElement("div")
balloon.className="balloon"
balloon.style.left=Math.random()*100+"%"
balloon.style.animationDuration=(10+Math.random()*6)+"s"
document.body.appendChild(balloon)
}

/* Confetti */

for(let i=0;i<50;i++){
let confetti=document.createElement("div")
confetti.className="confetti"
confetti.style.left=Math.random()*100+"%"
confetti.style.backgroundColor = "hsl(" + Math.random()*360 + ",100%,50%)"
confetti.style.animationDuration=(4+Math.random()*4)+"s"
document.body.appendChild(confetti)
}

</script>

</body>
</html>
"""

components.html(html_code, height=750)