import './App.css'
import {useState} from 'react'
import Navbar from './components/Navbar.jsx'
import { ProductList } from './components/ProductList.jsx'

function App() {

  // searchBar
  function handleSearch(searchTerm) {
    setSearchQuery(searchTerm)
  }

  const [searchQuery, setSearchQuery] = useState("")

  return (
    <>
      <Navbar handleSearch={handleSearch} />
      <ProductList />
      <p>Searching for: {searchQuery}</p>
    </>
  )
}

export default App
