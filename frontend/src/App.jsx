import { Routes, Route } from 'react-router-dom'
import Navbar from './components/Navbar'
import Home from './pages/Home'
import Predict from './pages/Predict'
import Results from './pages/Results'
import History from './pages/History'
import About from './pages/About'
import { ResultsProvider } from './hooks/useResults'

export default function App() {
  return (
    <ResultsProvider>
      <Navbar />
      <Routes>
        <Route path="/"                 element={<Home />} />
        <Route path="/predict/:disease" element={<Predict />} />
        <Route path="/results"          element={<Results />} />
        <Route path="/history"          element={<History />} />
        <Route path="/about"            element={<About />} />
      </Routes>
    </ResultsProvider>
  )
}
