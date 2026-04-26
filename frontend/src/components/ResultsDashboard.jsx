import React from 'react';

const Card = ({ title, value, subtitle, delayClass }) => (
  <div className={`glass-card p-6 flex flex-col items-center justify-center text-center opacity-0 ${delayClass} transition-all hover:bg-gray-50 hover:scale-105 duration-300`}>
    <h3 className="text-gray-500 text-sm font-medium uppercase tracking-wider mb-2">{title}</h3>
    <p className="text-3xl font-bold text-black">{value}</p>
    {subtitle && <p className="text-sm text-gray-400 mt-2">{subtitle}</p>}
  </div>
);

export default function ResultsDashboard({ results, onReset, onRegenerate }) {
  if (!results) return null;

  const renderTags = (tags) => {
    if (!tags) return null;
    return (
      <div className="flex flex-wrap gap-1 mt-2">
        {tags.map((tag, i) => {
          let bgColor = "bg-gray-200 text-gray-700";
          if (tag.includes('protein')) bgColor = "bg-blue-100 text-blue-700";
          if (tag.includes('calorie')) bgColor = "bg-green-100 text-green-700";
          if (tag.includes('carb')) bgColor = "bg-orange-100 text-orange-700";
          return (
            <span key={i} className={`text-[10px] font-bold px-2 py-0.5 rounded-full uppercase tracking-wide ${bgColor}`}>
              {tag.replace('-', ' ')}
            </span>
          );
        })}
      </div>
    );
  };

  return (
    <div className="w-full max-w-5xl mx-auto space-y-8 animate-fade-in pb-10">
      <div className="text-center space-y-2">
        <h2 className="text-3xl font-bold text-black">Your Personalized Plan</h2>
        <div className="flex flex-col items-center gap-1 mt-2">
          <span className="bg-gray-200 text-gray-800 text-xs font-bold px-3 py-1 rounded-full">{results.cluster_type}</span>
          <p className="text-gray-600 text-sm">{results.explanation_text}</p>
        </div>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
        <Card 
          title="BMI" 
          value={results.bmi.value} 
          subtitle={results.bmi.category}
          delayClass="animate-fade-in"
          style={{ animationDelay: '0.1s' }}
        />
        <Card 
          title="Daily Calories" 
          value={results.confidence_ranges?.calories || `${results.calories} kcal`}
          delayClass="animate-fade-in"
          style={{ animationDelay: '0.2s' }}
        />
        <Card 
          title="Protein" 
          value={results.confidence_ranges?.protein || `${results.macros?.protein_g}g`}
          delayClass="animate-fade-in"
          style={{ animationDelay: '0.3s' }}
        />
        <Card 
          title="Estimated Progress" 
          value="Weekly" 
          subtitle={results.progress_estimate}
          delayClass="animate-fade-in"
          style={{ animationDelay: '0.4s' }}
        />
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-4">
        {/* Macros Breakdown */}
        <div className="glass-card p-6 opacity-0 animate-fade-in" style={{ animationDelay: '0.5s' }}>
            <h3 className="text-gray-500 text-sm font-medium uppercase tracking-wider mb-4 border-b border-gray-200 pb-2">Macros Breakdown</h3>
            <ul className="space-y-4">
                <li className="flex justify-between items-center"><span className="text-gray-800 font-bold">Protein</span><span className="font-semibold text-black">{results.confidence_ranges?.protein || `${results.macros?.protein_g}g`}</span></li>
                <li className="flex justify-between items-center"><span className="text-gray-800 font-bold">Carbs</span><span className="font-semibold text-black">{results.confidence_ranges?.carbs || `${results.macros?.carbs_g}g`}</span></li>
                <li className="flex justify-between items-center"><span className="text-gray-800 font-bold">Fat</span><span className="font-semibold text-black">{results.confidence_ranges?.fat || `${results.macros?.fat_g}g`}</span></li>
            </ul>
            {results.muscle_gain_estimate && results.muscle_gain_estimate !== "N/A (Focus on maintenance/loss)" && (
              <div className="mt-6 pt-4 border-t border-gray-200">
                <h4 className="text-gray-500 text-xs font-bold uppercase tracking-wider mb-2">Muscle Gain Potential</h4>
                <p className="text-sm font-semibold text-blue-600">{results.muscle_gain_estimate}</p>
              </div>
            )}
        </div>

        {/* Weekly Workout Plans (Dynamic) */}
        <div className="lg:col-span-2 space-y-6 opacity-0 animate-fade-in" style={{ animationDelay: '0.6s' }}>
            {results.workout_plan?.map((plan, pIdx) => (
              <div key={pIdx} className="glass-card p-6">
                <div className="flex justify-between items-center border-b border-gray-200 pb-2 mb-4">
                  <h3 className="text-gray-500 text-sm font-medium uppercase tracking-wider">Option {pIdx + 1}: {plan.split_name}</h3>
                </div>
                
                <div className="space-y-4 h-80 overflow-y-auto pr-2">
                    {plan.days?.map((dayObj, idx) => (
                        <div key={idx} className="bg-gray-50 p-4 rounded-xl border border-gray-200">
                            <h4 className="font-bold text-black border-b border-gray-200 pb-2 mb-2">{dayObj.day}</h4>
                            {!dayObj.workout ? (
                              <p className="text-gray-500 text-sm italic">Rest Day - Focus on recovery and mobility.</p>
                            ) : (
                              <div>
                                <span className="text-xs font-bold text-gray-500 uppercase tracking-wider block mb-2">{dayObj.workout.variation_name}</span>
                                <ul className="space-y-2">
                                  {dayObj.workout.exercises.map((ex, eIdx) => (
                                    <li key={eIdx} className="flex justify-between text-sm">
                                      <span className="text-gray-800 font-medium">{ex.name}</span>
                                      <span className="text-gray-500 text-xs">{ex.sets} sets x {ex.reps}</span>
                                    </li>
                                  ))}
                                </ul>
                              </div>
                            )}
                        </div>
                    ))}
                </div>
              </div>
            ))}
        </div>
      </div>

      {/* Dynamic Meal Plan */}
      <div className="glass-card p-6 opacity-0 animate-fade-in" style={{ animationDelay: '0.7s' }}>
          <div className="flex flex-col sm:flex-row justify-between items-start sm:items-center border-b border-gray-200 pb-2 mb-4">
            <h3 className="text-gray-500 text-sm font-medium uppercase tracking-wider">Personalized Meal Options</h3>
          </div>
          
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6 mt-4">
            {Object.entries(results.meal_plan || {}).map(([mealType, options]) => (
              <div key={mealType} className="space-y-3">
                <h4 className="text-black font-bold uppercase tracking-wider text-sm border-b border-gray-100 pb-1">{mealType}</h4>
                {options.map((opt, i) => (
                  <div key={i} className="bg-gray-50 p-4 rounded-xl border border-gray-200 hover:bg-gray-100 transition-colors shadow-sm">
                    <p className="text-sm text-gray-800 font-medium leading-relaxed">{opt.name}</p>
                    {renderTags(opt.tags)}
                  </div>
                ))}
              </div>
            ))}
          </div>
      </div>

      <div className="flex justify-center mt-8 gap-4">
        <button onClick={onReset} className="px-8 py-3 rounded-full border border-gray-300 hover:bg-gray-200 transition-colors text-black font-medium shadow-sm">
            Start Over
        </button>
        <button onClick={onRegenerate} className="px-8 py-3 rounded-full bg-black text-white hover:bg-gray-800 transition-colors font-medium shadow-md flex items-center gap-2">
            Regenerate Plan
        </button>
      </div>

    </div>
  );
}
