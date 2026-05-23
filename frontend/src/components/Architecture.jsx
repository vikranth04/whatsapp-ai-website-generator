import React from 'react';
import { MessageSquare, ArrowRight, Brain, Code, Rocket } from 'lucide-react';

const Step = ({ icon: Icon, title, description, isLast }) => (
  <div className="flex flex-col items-center flex-1 text-center group">
    <div className="relative">
      <div className="w-16 h-16 rounded-2xl bg-white dark:bg-slate-900 border-2 border-slate-100 dark:border-slate-800 flex items-center justify-center text-whatsapp-teal shadow-lg group-hover:scale-110 transition-transform z-10 relative">
        <Icon className="w-8 h-8" />
      </div>
      {!isLast && (
        <div className="hidden lg:block absolute top-1/2 left-full w-full h-0.5 bg-slate-100 dark:bg-slate-800 -translate-y-1/2 -z-0">
          <div className="absolute right-0 top-1/2 -translate-y-1/2">
            <ArrowRight className="w-4 h-4 text-slate-300 dark:text-slate-600" />
          </div>
        </div>
      )}
    </div>
    <h4 className="mt-6 font-bold text-lg">{title}</h4>
    <p className="mt-2 text-sm text-slate-500 dark:text-slate-400 px-4">{description}</p>
  </div>
);

const Architecture = () => {
  return (
    <section className="py-24 px-4 bg-slate-50 dark:bg-slate-900/50">
      <div className="max-w-7xl mx-auto">
        <div className="text-center mb-16">
          <span className="text-whatsapp-teal font-bold text-sm tracking-widest uppercase mb-2 block">System Design</span>
          <h2 className="text-3xl md:text-5xl font-bold">How the Magic Happens</h2>
        </div>

        <div className="flex flex-col lg:flex-row gap-12 lg:gap-0 items-start">
          <Step
            icon={MessageSquare}
            title="User Prompt"
            description="You provide a natural language description of your website."
          />
          <Step
            icon={Brain}
            title="AI Processing"
            description="Gemini AI extracts features, themes, and business logic."
          />
          <Step
            icon={Code}
            title="Code Generation"
            description="Our system builds a complete React project from scratch."
          />
          <Step
            icon={Rocket}
            title="Ready to Preview"
            description="Your professional site is served locally for instant viewing."
            isLast
          />
        </div>
      </div>
    </section>
  );
};

export default Architecture;
