import { useState } from "react"
import { Moon, Sun, CheckCircle2 } from "lucide-react"
import { Button } from "@/components/ui/button"

export default function App() {
  const [dark, setDark] = useState(false)

  function toggleTheme() {
    document.documentElement.classList.toggle("dark", !dark)
    setDark(!dark)
  }

  return (
    <main className="min-h-screen bg-background text-foreground flex items-center justify-center p-6">
      <section className="w-full max-w-lg rounded-xl border bg-card p-8 shadow-sm">
        <div className="flex items-center justify-between">
          <h1 className="font-heading text-4xl font-bold">
            SKEIN
          </h1>
          <Button variant="outline" size="icon" onClick={toggleTheme}
            aria-label="Toggle theme">
            {dark ? <Sun /> : <Moon />}
          </Button>
        </div>

        <p className="mt-2 text-muted-foreground">
          Follow the thread.
        </p>

        <div className="mt-8 rounded-lg border p-4">
          <div className="flex items-center gap-2">
            <CheckCircle2 className="size-5 text-primary" />
            Environment smoke test
          </div>
          <p className="mt-3 font-mono text-sm">
            SKEIN-ENV-001
          </p>
        </div>

        <div className="mt-6 flex flex-wrap gap-3">
          <Button>Primary</Button>
          <Button variant="secondary">Secondary</Button>
          <Button variant="outline">Outline</Button>
        </div>
      </section>
    </main>
  )
}
