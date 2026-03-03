import { useState ,useEffect, Children } from 'react'
import reactLogo from './assets/react.svg'
import viteLogo from '/vite.svg'
import './App.css'
import axios from 'axios'
let counter = 4
function App() {
  const [id ,setid]=useState(1)



  return(<div>
    <button onClick={()=>{setid(1)}}>1</button>
    <button onClick={()=>{setid(2)}}>2</button>
    <button onClick={()=>{setid(3)}}>3</button>
    <button onClick={()=>{setid(4)}}>4</button>
    <Todo id={id} />
  </div>
    
  )







}

function Todo({id}){
  const [todo,setTodo]= useState([]);

  useEffect(()=>{
    axios.get('https://sum-server.100xdevs.com/todo?id='+id)
    .then(function(res){
      setTodo(res.data.todo)
    })
  },[id]);

  return (<div>
    <h1>{todo.title}</h1>
    <h3>{todo.description}</h3>
  </div>)
}




























  // return <div>
  //   <CardWrapper>
  //     hi there
  //   </CardWrapper>
  // </div>
    {/* {/* <CardWrapper innerComponent ={<TextComponent/>}/>
  </div>
}
function CardWrapper({innerComponent}){
  return <div style={{border :"2px solid black",padding:"20px"}}>
    {innerComponent}

  </div>
}

function TextComponent(){
  return <div>
    hi there
  </div>

} */}
  {/* // const [title, setTitle] = useState("saura1")
  // function updateTitle(){
  //   setTitle("this is my name "+Math.random()) */}
  {/*
//   const [todos,setTodos]=useState([{ 
//     id:1,
//     title:"go to gym",
//     description:"go to gg"
//   },{
//     id:2,
//     title:"go to jevan",
//     description:"go to ggg"

//   },{
//     id:3,
//     title:"go to jevan",
//     description:"got ot class"

//   }])
//   function addTodo(){
//     setTodos([...todos,{
//       id:counter++,
//       title:Math.random(),
//       description:"eat and repeat"

//     }])
//   }
 
//   return (
//    <div>
//      {/* <Header title={title} />
//      <button onClick={updateTitle}>Update the title</button>
   
//     <Header title="sshi1" />
//     <Header title="saura" />
//     <Header title="saura" />
//     <Header title="saura" /> */

//     <button onClick={addTodo}>Add a todo</button>
//     {
//       todos.map(todo=><Todo key={todo.id} title={todo.title} description={todo.description}/>
//       )
//     }

//    </div>
//   )
// }
// function HeaderwithButton(){
//   const [title, setTitle] = useState("saura1")
//   function updateTitle(){
//     setTitle("this is my name "+Math.random())
//   }
//   return <div>
//      <Header title={title} />
//   <button onClick={updateTitle}>Update the title</button>
   
//   </div>
 


// }
// const Header = memo(function Header({title}){
//   return <div>
//     {title}
//   </div>
// })

// function Todo({title,description}){
//   return <div>
//     <h1>
//       {title}
//     </h1>
//     <h4>{description}</h4>
//   </div>
/*/ */}
// }

// function TextComponent(){
//   return <div>
//     hi there
//   </div>
// }

export default App
