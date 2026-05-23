import React, { useState, useEffect } from 'react';
import { CheckCircle2, Circle } from 'lucide-react';

const steps = [
  "Understanding requirements...",
  "Generating website structure...",
  "Creating content...",
  "Preparing deployment...",
  "Finalizing website..."
];

const LoadingState = () => {
  const [currentStep, setCurrentStep] = useState(0);

  useEffect(() => {
    const interval = setInterval(() => {
      setCurrentStep((prev) => (prev < steps.length - 1 ? prev + 1 : prev));
    }, 2000);
    return () => clearInterval(interval);
  }, []);

  return (
    <div className="max-w-md mx-auto px-4 py-12">
      <div className="bg-white dark:bg-slate-900 rounded-3xl p-8 shadow-xl border border-slate-200 dark:border-slate-800">
        <div className="flex flex-col items-center text-center mb-8">
          <div className="w-16 h-16 border-4 border-whatsapp-light/20 border-t-whatsapp-teal rounded-full animate-spin mb-4"></div>
          <h3 className="text-xl font-bold">Generating Your Site</h3>
          <p className="text-sm text-slate-500">This usually takes about 10-15 seconds</p>
        </div>

        <div className="space-y-4">
          {steps.map((step, idx) => (
            <div
              key={idx}
              className={`flex items-center gap-3 transition-opacity duration-500 ${
                idx > currentStep ? 'opacity-30' : 'opacity-100'
              }`}
            >
              {idx < currentStep ? (
                <CheckCircle2 className="w-5 h-5 text-whatsapp-teal" />
              ) : idx === currentStep ? (
                <div className="w-5 h-5 border-2 border-whatsapp-teal border-t-transparent rounded-full animate-spin"></div>
              ) : (
                <Circle className="w-5 h-5 text-slate-300" />
              )}
              <span className={`text-sm font-medium ${idx === currentStep ? 'text-whatsapp-teal' : 'text-slate-600 dark:text-slate-400'}`}>
                {step}
              </span>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
};

export default LoadingState;
