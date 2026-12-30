import { useState } from 'react'

export function SearchBar({ handleSearch }) {

    const [searchTerm, setSearchTerm] = useState("")

    function handleSubmit(e) {
        e.preventDefault()
        handleSearch(searchTerm)
    }
    
    return (
        <form className="search-bar" onSubmit={handleSubmit}>
            <input
                type='text'
                placeholder='Product name'
                value={searchTerm}
                onChange={(e) => setSearchTerm(e.target.value)}
            />
            <button type="submit">
                ⌕
            </button>
        </form>
    )
}