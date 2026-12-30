import logo from '../assets/logo.png'
import './Navbar.css'
import { SearchBar } from './SearchBar'

export default function Navbar({handleSearch}) {
    return (
        <nav className="navbar">
            <div className="nav-container">
            <div className="logo">
                <img src={logo} alt="sw logo"/>
                <h1>Shop Wise</h1>
            </div>
            <div className="nav-links">
                <SearchBar handleSearch={handleSearch}/>
                <a href="#">Home</a>
                <a href="#">Products</a>
            </div>
            </div>
        </nav>
    )
}