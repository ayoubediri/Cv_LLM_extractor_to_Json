import { useCallback, useEffect, useState } from "react";
import { UploadZone } from "@/components/UploadZone";
import { ResultsView } from "@/components/ResultsView";
import type { CVStructure } from "@/types";
import { Sparkles, AlertCircle } from "lucide-react";

const API_URL = import.meta.env.VITE_API_URL || "http://localhost:8000";

function App() {
  const [selectedFile, setSelectedFile] = useState<File | null>(null);
  const [isLoading, setIsLoading] = useState(false);
  const [result, setResult] = useState<CVStructure | null>(null);
  const [error, setError] = useState<string | null>(null);

  const parseCv = useCallback(
    async (formData: FormData) => {
      setIsLoading(true);
      setError(null);
      setResult(null);

      try {
        const res = await fetch(`${API_URL}/api/parse`, {
          method: "POST",
          body: formData,
        });

        if (!res.ok) {
          const errBody = await res.json().catch(() => null);
          throw new Error(
            errBody?.detail || `Server error: ${res.status}`
          );
        }

        const data: CVStructure = await res.json();
        setResult(data);
      } catch (err) {
        setError(
          err instanceof Error ? err.message : "An unexpected error occurred"
        );
      } finally {
        setIsLoading(false);
      }
    },
    []
  );

  useEffect(() => {
    const handler = (e: Event) => {
      const formData = (e as CustomEvent<FormData>).detail;
      parseCv(formData);
    };
    window.addEventListener("parse-cv", handler);
    return () => window.removeEventListener("parse-cv", handler);
  }, [parseCv]);

  return (
    <div className="animated-bg min-h-screen">
      {/* Header */}
      <header className="sticky top-0 z-50 glass border-b border-border/30">
        <div className="mx-auto flex h-16 max-w-6xl items-center justify-between px-6">
          <div className="flex items-center gap-3">
            <div className="flex h-9 w-9 items-center justify-center rounded-xl bg-gradient-to-br from-accent-blue to-accent-purple">
              <Sparkles className="h-5 w-5 text-white" />
            </div>
            <div>
              <h1 className="text-base font-bold gradient-text">
                CV Parser
              </h1>
              <p className="text-[10px] uppercase tracking-widest text-muted-foreground">
                LLM-Powered Extraction
              </p>
            </div>
          </div>
          <div className="flex items-center gap-2">
            <span className="h-2 w-2 rounded-full bg-accent-teal animate-pulse" />
            <span className="text-xs text-muted-foreground">
              Ollama Connected
            </span>
          </div>
        </div>
      </header>

      {/* Main Content */}
      <main className="mx-auto max-w-6xl px-6 py-10">
        <div className="mb-10 text-center">
          <h2 className="text-3xl font-bold gradient-text sm:text-4xl">
            Extract Structured Data from CVs
          </h2>
          <p className="mt-3 text-sm text-muted-foreground max-w-xl mx-auto">
            Upload a PDF resume and let our LLM-powered parser extract
            contact info, experience, education, skills, and more into
            structured JSON.
          </p>
        </div>

        <div
          className={`grid gap-8 ${
            result || error
              ? "lg:grid-cols-[380px_1fr]"
              : "mx-auto max-w-md"
          }`}
        >
          {/* Left column - Upload */}
          <div className="space-y-6">
            <div className="glass rounded-2xl p-6 pulse-glow">
              <h3 className="mb-4 text-sm font-semibold uppercase tracking-wider text-muted-foreground">
                Upload CV
              </h3>
              <UploadZone
                onFileSelect={setSelectedFile}
                isLoading={isLoading}
                selectedFile={selectedFile}
                onClear={() => {
                  setSelectedFile(null);
                  setResult(null);
                  setError(null);
                }}
              />
            </div>

            {/* Loading indicator */}
            {isLoading && (
              <div className="glass rounded-2xl p-6 animate-in fade-in-0 duration-300">
                <div className="flex items-center gap-3">
                  <div className="h-10 w-10 rounded-xl bg-accent-purple/10 flex items-center justify-center">
                    <span className="h-5 w-5 animate-spin-slow rounded-full border-2 border-accent-purple/30 border-t-accent-purple" />
                  </div>
                  <div>
                    <p className="text-sm font-medium">Processing...</p>
                    <p className="text-xs text-muted-foreground">
                      LLM is analyzing your CV
                    </p>
                  </div>
                </div>
              </div>
            )}
          </div>

          {/* Right column - Results */}
          {(result || error) && (
            <div className="animate-in fade-in-0 slide-in-from-right-4 duration-500">
              {error ? (
                <div className="glass rounded-2xl p-6 border-l-2 border-l-destructive/50">
                  <div className="flex items-start gap-3">
                    <AlertCircle className="h-5 w-5 shrink-0 text-destructive mt-0.5" />
                    <div>
                      <h3 className="text-sm font-semibold text-destructive">
                        Parsing Failed
                      </h3>
                      <p className="mt-1 text-sm text-muted-foreground">
                        {error}
                      </p>
                    </div>
                  </div>
                </div>
              ) : result ? (
                <ResultsView data={result} />
              ) : null}
            </div>
          )}
        </div>
      </main>

      {/* Footer */}
      <footer className="border-t border-border/20 py-6 text-center">
        <p className="text-xs text-muted-foreground">
          Powered by Ollama &amp; LangChain · Built with React &amp;
          Shadcn/ui
        </p>
      </footer>
    </div>
  );
}

export default App;
