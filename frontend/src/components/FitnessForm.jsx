import { useState } from 'react';

export default function FitnessForm({ onSubmit, loading }) {
  const [formData, setFormData] = useState({
    height: '', weight: '', age: '', gender: 'Male', goal: 'Maintain', activityLevel: 'Moderately Active', dietaryPreference: 'Non-Vegetarian'
  });

  const handleChange = (e) => setFormData({ ...formData, [e.target.name]: e.target.value });

  const handleSubmit = (e) => {
    e.preventDefault();
    onSubmit({
        height: parseFloat(formData.height),
        weight: parseFloat(formData.weight),
        age: parseInt(formData.age),
        gender: formData.gender,
        goal: formData.goal,
        activity_level: formData.activityLevel,
        dietary_preference: formData.dietaryPreference
    });
  };

  return (
    <div className="glass-card p-8 w-full max-w-md animate-fade-in-up">
      <h2 className="text-2xl font-bold mb-6 text-center text-black">Your Details</h2>
      <form onSubmit={handleSubmit} className="space-y-4">
        
        <div className="grid grid-cols-2 gap-4">
          <div className="flex flex-col">
            <label className="text-sm text-gray-600 mb-1 ml-1">Height (cm)</label>
            <input required type="number" name="height" value={formData.height} onChange={handleChange} className="glass-input" placeholder="175" />
          </div>
          <div className="flex flex-col">
            <label className="text-sm text-gray-600 mb-1 ml-1">Weight (kg)</label>
            <input required step="0.1" type="number" name="weight" value={formData.weight} onChange={handleChange} className="glass-input" placeholder="70" />
          </div>
        </div>

        <div className="flex flex-col">
            <label className="text-sm text-gray-600 mb-1 ml-1">Age</label>
            <input required type="number" name="age" value={formData.age} onChange={handleChange} className="glass-input" placeholder="25" />
        </div>

        <div className="grid grid-cols-2 gap-4">
          <div className="flex flex-col">
              <label className="text-sm text-gray-600 mb-1 ml-1">Gender</label>
              <select name="gender" value={formData.gender} onChange={handleChange} className="glass-input">
                <option value="Male">Male</option>
                <option value="Female">Female</option>
              </select>
          </div>
          <div className="flex flex-col">
              <label className="text-sm text-gray-600 mb-1 ml-1">Goal</label>
              <select name="goal" value={formData.goal} onChange={handleChange} className="glass-input">
                <option value="Loss">Fat Loss</option>
                <option value="Maintain">Maintain</option>
                <option value="Gain">Muscle Gain</option>
              </select>
          </div>
        </div>

        <div className="flex flex-col">
            <label className="text-sm text-gray-600 mb-1 ml-1">Dietary Preference</label>
            <select name="dietaryPreference" value={formData.dietaryPreference} onChange={handleChange} className="glass-input">
                <option value="Vegetarian">Vegetarian Only</option>
                <option value="Non-Vegetarian">Non-Vegetarian (Include Veg)</option>
            </select>
        </div>

        <div className="flex flex-col">
            <label className="text-sm text-gray-600 mb-1 ml-1">Activity Level</label>
            <select name="activityLevel" value={formData.activityLevel} onChange={handleChange} className="glass-input">
              <option value="Sedentary">Sedentary (Little to no exercise)</option>
              <option value="Lightly Active">Lightly Active (1-3 days/week)</option>
              <option value="Moderately Active">Moderately Active (3-5 days/week)</option>
              <option value="Very Active">Very Active (6-7 days/week)</option>
              <option value="Extra Active">Extra Active (Very physical job)</option>
            </select>
        </div>

        <button disabled={loading} type="submit" className="w-full mt-6 py-3 btn-primary flex justify-center items-center">
          {loading ? (
            <svg className="animate-spin h-5 w-5 text-white" xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24">
              <circle className="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="4"></circle>
              <path className="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"></path>
            </svg>
          ) : "Generate Plan"}
        </button>
      </form>
    </div>
  );
}
