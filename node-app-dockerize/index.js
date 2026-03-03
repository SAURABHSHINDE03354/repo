const express = require('express');
const app = express()

const PORT = 8000
app.get("/",(req,res)=>{
    res.json({message:"hey Iam a container"})
})

app.listen(PORT,()=>console.log(`sever started on the PORT: ${PORT}`))
