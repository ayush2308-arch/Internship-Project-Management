function showMatch(){

let student=document.getElementById("student").value
let job=document.getElementById("job").value

fetch("/match",{

method:"POST",
headers:{
"Content-Type":"application/x-www-form-urlencoded"
},

body:`student_skills=${student}&job_skills=${job}`

})
.then(res=>res.json())
.then(data=>{

document.getElementById("result").innerHTML=

"Match Percentage : "+data.match_percentage+"%"

})

}