import { createContext, useContext, useState } from 'react'
const Ctx = createContext(null)
export function ResultsProvider({ children }) {
  const [results, setResults] = useState(null)
  return <Ctx.Provider value={{ results, setResults }}>{children}</Ctx.Provider>
}
export function useResults() { return useContext(Ctx) }
