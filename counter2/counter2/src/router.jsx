import { About } from "./about";
import {Contact} from './contact';
import Home from "./home";
import React from 'react'
import {BrowserRouter,Routes,Route} from 'react-router-dom'
import Navbar from "./navbar";

export default function Router() {
  return (
    <div>
        <BrowserRouter>
        <Navbar/>

        <Routes>
            <Route exact path="/" element={<Home/>}/>
            <Route exact path="/contact" element={<Contact/>}/>
            <Route exact path="/about" element={<About/>}/>
        </Routes>
        </BrowserRouter>
      
    </div>
  )
}





