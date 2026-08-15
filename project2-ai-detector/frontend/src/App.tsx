import { useState } from "react";

interface SentenceResult {
  sentence: string;
  score: number | null;
  flagged: boolean;
  reasons: string[];
}

interface AnalyzeResponse {
  sentences: SentenceResult[];
  overall_burstiness: number;
  overall_ngram_diversity: number;
  overall_sentence_length_variance: number;
  likely_ai_written: boolean;
  ai_flag_ratio: number;
}

function App() {
  const [essay, setEssay] = useState("");
  const [result, setResult] = useState<AnalyzeResponse | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const handleAnalyze = async () => {
    setLoading(true);
    setError("");
    setResult(null);
    try {
      const res = await fetch("http://localhost:8000/analyze", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ text: essay }),
      });
      if (!res.ok) throw new Error("Server error");
      const data = await res.json();
      setResult(data);
    } catch (e) {
      setError("Could not reach the backend. Is uvicorn running on port 8000?");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div style={{ maxWidth: 850, margin: "40px auto", fontFamily: "sans-serif", padding: "0 20px" }}>
      <h1>AI Essay Detector</h1>
      <p style={{ color: "#666" }}>
        Paste an admissions essay below. Flagged sentences are highlighted, with reasons shown on hover.
      </p>

      <textarea
        value={essay}
        onChange={(e) => setEssay(e.target.value)}
        rows={12}
        style={{ width: "100%", padding: 10, fontSize: 14, fontFamily: "inherit" }}
        placeholder="Paste an essay here..."
      />

      <div style={{ marginTop: 12 }}>
        <button
          onClick={handleAnalyze}
          disabled={loading || !essay.trim()}
          style={{ padding: "10px 20px", fontSize: 14, cursor: "pointer" }}
        >
          {loading ? "Analyzing (first run downloads model, ~30s)..." : "Analyze Essay"}
        </button>
      </div>

      {error && <p style={{ color: "red", marginTop: 16 }}>{error}</p>}

      {result && (
        <div style={{ marginTop: 30 }}>
          <div
            style={{
              padding: 16,
              background: result.likely_ai_written ? "#fff0f0" : "#f0fff4",
              border: `1px solid ${result.likely_ai_written ? "#f5b5b5" : "#b5e5c5"}`,
              borderRadius: 6,
              marginBottom: 20,
            }}
          >
            <strong>
              {result.likely_ai_written ? "Likely contains AI-generated text" : "Likely human-written"}
            </strong>
            <div style={{ fontSize: 13, color: "#555", marginTop: 6 }}>
              {Math.round(result.ai_flag_ratio * 100)}% of sentences flagged &middot; burstiness:{" "}
              {result.overall_burstiness} &middot; n-gram diversity: {result.overall_ngram_diversity} &middot;
              sentence-length variance: {result.overall_sentence_length_variance}
            </div>
          </div>

          <h3>Sentence-level breakdown</h3>
          {result.sentences.map((s, i) => (
            <p
              key={i}
              title={s.reasons.length ? s.reasons.join(" | ") : "No flags"}
              style={{
                background: s.flagged ? "#ffe0e0" : "transparent",
                padding: "6px 8px",
                borderRadius: 4,
                lineHeight: 1.5,
                cursor: s.reasons.length ? "help" : "default",
              }}
            >
              {s.sentence}
              {s.flagged && (
                <span style={{ fontSize: 11, color: "#a33", marginLeft: 8 }}>
                  ⚠ {s.reasons.length} signal{s.reasons.length > 1 ? "s" : ""}
                </span>
              )}
            </p>
          ))}
        </div>
      )}
    </div>
  );
}

export default App;