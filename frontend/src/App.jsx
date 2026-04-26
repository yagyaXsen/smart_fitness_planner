import { useState } from 'react';
import FitnessForm from './components/FitnessForm';
import ResultsDashboard from './components/ResultsDashboard';

function App() {
  const [loading, setLoading] = useState(false);
  const [results, setResults] = useState(null);
  const [error, setError] = useState(null);
  const [lastFormData, setLastFormData] = useState(null);

  const handleSubmit = async (formData) => {
    setLoading(true);
    setError(null);
    setLastFormData(formData);
    try {
      // In production, this should point to an environment variable matching the backend URL
      const response = await fetch('https://smart-fitness-planner.onrender.com/predict', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify(formData),
      });

      if (!response.ok) {
        const errorData = await response.json();
        const errorMessage = typeof errorData.detail === 'string' 
          ? errorData.detail 
          : errorData.detail?.[0]?.msg || 'Invalid input provided';
        throw new Error(errorMessage);
      }

      const data = await response.json();
      setResults(data);
    } catch (err) {
      setError(err.message || 'Something went wrong');
    } finally {
      setTimeout(() => setLoading(false), 500); // Slight artificial delay for UX
    }
  };

  const handleReset = () => {
    setResults(null);
    setError(null);
    setLastFormData(null);
  };

  const handleRegenerate = () => {
    if (lastFormData) {
      handleSubmit(lastFormData);
    }
  };

  return (
    <div className="min-h-screen relative flex flex-col font-sans">
      
      {/* Background Graphic Effects */}
      <div className="absolute top-0 -left-64 w-96 h-96 bg-gray-200 rounded-full mix-blend-multiply filter blur-[100px] opacity-70 animate-pulse"></div>
      <div className="absolute bottom-0 -right-64 w-[500px] h-[500px] bg-gray-300 rounded-full mix-blend-multiply filter blur-[120px] opacity-70 animate-pulse" style={{animationDelay: '2s'}}></div>
      
      <main className="flex-1 relative z-10 container mx-auto px-4 py-12 flex flex-col items-center justify-center min-h-screen">
        
        {/* Header */}
        {!results && (
          <div className="text-center mb-10 animate-fade-in-up">
            <h1 className="text-4xl md:text-5xl font-extrabold text-black mb-4 drop-shadow-sm">
              Smart Fitness Planner
            </h1>
            <p className="text-lg text-gray-600 max-w-xl mx-auto">
              Get personalized macro targets and workout routines mapped to your goals using Machine Learning.
            </p>
          </div>
        )}

        {/* Content Area */}
        <div className="w-full flex justify-center">
          {error && (
            <div className="absolute top-6 left-1/2 transform -translate-x-1/2 bg-red-500/20 border border-red-500/50 text-red-100 px-6 py-3 rounded-lg z-50 animate-fade-in shadow-xl backdrop-blur-md">
              {error}
            </div>
          )}
          
          {!results ? (
            <FitnessForm onSubmit={handleSubmit} loading={loading} />
          ) : (
            <ResultsDashboard results={results} onReset={handleReset} onRegenerate={handleRegenerate} />
          )}
        </div>
      </main>
      
      {/* Footer */}
      <footer className="relative z-10 w-full py-6 text-center text-gray-400 text-sm">
      </footer>
    </div>
  );
}

export default App;
