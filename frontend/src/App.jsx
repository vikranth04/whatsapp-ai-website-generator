import React, { useState } from 'react';
import Navbar from './components/Navbar';
import Hero from './components/Hero';
import PromptBox from './components/PromptBox';
import LoadingState from './components/LoadingState';
import ResultCard from './components/ResultCard';
import Footer from './components/Footer';
import { useTheme } from './hooks/useTheme';
import { generateSite } from './services/api';
import { AlertCircle, RefreshCw } from 'lucide-react';

function App() {
  const { theme, toggleTheme } = useTheme();
  const [isLoading, setIsLoading] = useState(false);
  const [result, setResult] = useState(null);
  const [error, setError] = useState(null);

  const handleGenerate = async (prompt) => {
    setIsLoading(true);
    setResult(null);
    setError(null);

    try {
      const data = await generateSite(prompt);
      setResult(data);
    } catch (err) {
      setError(err.message || 'Something went wrong. Please check if the backend is running.');
    } finally {
      setIsLoading(false);
    }
  };

  const reset = () => {
    setResult(null);
    setError(null);
    setIsLoading(false);
  };

  return (
    <div className="min-h-screen">
      <Navbar theme={theme} toggleTheme={toggleTheme} />

      <main className="pb-20">
        {!result && !isLoading && (
          <>
            <Hero />
            <PromptBox onGenerate={handleGenerate} isLoading={isLoading} />
          </>
        )}

        {isLoading && <div className="pt-32"><LoadingState /></div>}

        {result && (
          <div className="pt-24 min-h-[80vh] flex flex-col items-center justify-center">
            <ResultCard result={result} />
            <div className="text-center mt-8">
              <button
                onClick={reset}
                className="inline-flex items-center gap-2 text-slate-500 hover:text-whatsapp-teal transition-colors font-medium"
              >
                <RefreshCw className="w-4 h-4" />
                Generate another website
              </button>
            </div>
          </div>
        )}

        {error && (
          <div className="max-w-md mx-auto mt-32 px-4 min-h-[60vh] flex flex-col items-center justify-center">
            <div className="bg-red-50 dark:bg-red-950/20 border border-red-200 dark:border-red-900/50 rounded-3xl p-6 text-center">
              <div className="w-12 h-12 bg-red-100 dark:bg-red-900/30 text-red-600 dark:text-red-400 rounded-full flex items-center justify-center mx-auto mb-4">
                <AlertCircle className="w-6 h-6" />
              </div>
              <h3 className="text-lg font-bold text-red-900 dark:text-red-100 mb-2">Generation Failed</h3>
              <p className="text-red-600 dark:text-red-400 text-sm mb-6">{error}</p>
              <button
                onClick={reset}
                className="bg-red-600 hover:bg-red-700 text-white font-bold py-3 px-8 rounded-2xl transition-all shadow-lg"
              >
                Try Again
              </button>
            </div>
          </div>
        )}
      </main>

      <Footer />
    </div>
  );
}

export default App;
