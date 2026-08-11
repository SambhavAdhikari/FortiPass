import { useState } from "react";
import "./styles/App.css";

interface AnalysisResult {
  password_length: number;
  entropy: number;
  score: number;
  strength: string;
  has_uppercase: boolean;
  has_lowercase: boolean;
  has_numbers: boolean;
  has_symbols: boolean;
  warnings: string[];
  suggestions: string[];
}

function App() {
  const [password, setPassword] = useState("");
  const [result, setResult] = useState<AnalysisResult | null>(null);
  const [loading, setLoading] = useState(false);

  const analyzePassword = async () => {
    if (!password) {
      setResult(null);
      return;
    }

    setLoading(true);

    try {
      const response = await fetch(
        "http://127.0.0.1:8000/password/analyze",
        {
          method: "POST",
          headers: {
            "Content-Type": "application/json",
          },
          body: JSON.stringify({
            password: password,
          }),
        }
      );

      if (!response.ok) {
        throw new Error("Failed to analyze password");
      }

      const data: AnalysisResult = await response.json();

      setResult(data);
    } catch (error) {
      console.error(error);
      alert("Could not connect to FortiPass API.");
    } finally {
      setLoading(false);
    }
  };

  const getStrengthClass = () => {
    if (!result) return "";

    switch (result.strength) {
      case "Very Strong":
        return "very-strong";
      case "Strong":
        return "strong";
      case "Medium":
        return "medium";
      case "Weak":
        return "weak";
      default:
        return "very-weak";
    }
  };

  return (
    <div className="app">
      <header className="navbar">
        <div className="logo">
          <span className="logo-icon">🔐</span>
          <span>FortiPass</span>
        </div>

        <div className="nav-badge">
          Security Analyzer
        </div>
      </header>

      <main className="container">

        <section className="hero">
          <div className="hero-badge">
            🛡️ Privacy-first password security
          </div>

          <h1>
            How strong is your
            <span> password?</span>
          </h1>

          <p>
            Analyze password strength, entropy and security
            weaknesses with FortiPass.
          </p>
        </section>

        <section className="analyzer-card">

          <label htmlFor="password">
            Enter your password
          </label>

          <div className="password-input-container">
            <input
              id="password"
              type="password"
              value={password}
              placeholder="Enter a password to analyze..."
              onChange={(e) => setPassword(e.target.value)}
            />

            <button
              className="analyze-button"
              onClick={analyzePassword}
              disabled={loading}
            >
              {loading ? "Analyzing..." : "Analyze"}
            </button>
          </div>

          <div className="privacy-note">
            🔒 Your password is processed for analysis and is not stored.
          </div>

        </section>

        {result && (
          <section className="results">

            <div className="strength-card">

              <div className="strength-header">
                <div>
                  <p className="small-title">
                    PASSWORD STRENGTH
                  </p>

                  <h2 className={getStrengthClass()}>
                    {result.strength}
                  </h2>
                </div>

                <div className={`score ${getStrengthClass()}`}>
                  {result.score}
                  <span>/100</span>
                </div>
              </div>

              <div className="progress-background">
                <div
                  className={`progress-bar ${getStrengthClass()}`}
                  style={{
                    width: `${result.score}%`,
                  }}
                />
              </div>

            </div>

            <div className="stats-grid">

              <div className="stat-card">
                <span>📏</span>
                <p>Length</p>
                <strong>
                  {result.password_length}
                </strong>
                <small>characters</small>
              </div>

              <div className="stat-card">
                <span>🧮</span>
                <p>Entropy</p>
                <strong>
                  {result.entropy}
                </strong>
                <small>bits</small>
              </div>

              <div className="stat-card">
                <span>🔠</span>
                <p>Uppercase</p>
                <strong>
                  {result.has_uppercase ? "✓" : "✗"}
                </strong>
                <small>letters</small>
              </div>

              <div className="stat-card">
                <span>🔢</span>
                <p>Numbers</p>
                <strong>
                  {result.has_numbers ? "✓" : "✗"}
                </strong>
                <small>digits</small>
              </div>

            </div>

            <div className="analysis-grid">

              <div className="info-card">

                <h3>Security checks</h3>

                <div className="check">
                  <span>
                    {result.has_uppercase ? "✓" : "✗"}
                  </span>
                  Uppercase letters
                </div>

                <div className="check">
                  <span>
                    {result.has_lowercase ? "✓" : "✗"}
                  </span>
                  Lowercase letters
                </div>

                <div className="check">
                  <span>
                    {result.has_numbers ? "✓" : "✗"}
                  </span>
                  Numbers
                </div>

                <div className="check">
                  <span>
                    {result.has_symbols ? "✓" : "✗"}
                  </span>
                  Special characters
                </div>

              </div>

              <div className="info-card">

                <h3>Recommendations</h3>

                {result.suggestions.length === 0 ? (
                  <p className="success">
                    ✓ No major improvements detected.
                  </p>
                ) : (
                  result.suggestions.map(
                    (suggestion, index) => (
                      <div
                        className="recommendation"
                        key={index}
                      >
                        💡 {suggestion}
                      </div>
                    )
                  )
                )}

              </div>

            </div>

            {result.warnings.length > 0 && (
              <div className="warning-card">

                <h3>⚠️ Security warnings</h3>

                {result.warnings.map(
                  (warning, index) => (
                    <p key={index}>
                      • {warning}
                    </p>
                  )
                )}

              </div>
            )}

          </section>
        )}

      </main>

      <footer>
        <p>
          FortiPass • Password Security Analyzer
        </p>

        <p>
          Built for cybersecurity education
        </p>
      </footer>

    </div>
  );
}

export default App;