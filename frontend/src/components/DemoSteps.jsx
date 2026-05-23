import React from 'react';

const DemoSteps = () => {
  const steps = [
    {
      number: "01",
      title: "Enter your prompt",
      description: "Type a short description of the business or portfolio you want to build in our chat interface."
    },
    {
      number: "02",
      title: "AI processes request",
      description: "Our backend analyzes your text to determine the best layout, color scheme, and content."
    },
    {
      number: "03",
      title: "Website generates",
      description: "In seconds, all source files are created, including components, assets, and styling."
    },
    {
      number: "04",
      title: "Live URL returned",
      description: "You get a direct link to preview your new website instantly in your local browser."
    }
  ];

  return (
    <section id="how-it-works" className="py-24 px-4 overflow-hidden">
      <div className="max-w-7xl mx-auto">
        <div className="flex flex-col lg:flex-row gap-16 items-center">
          <div className="lg:w-1/2">
            <h2 className="text-3xl md:text-5xl font-bold mb-8">Simple Steps to Your New Site</h2>
            <div className="space-y-8">
              {steps.map((step, idx) => (
                <div key={idx} className="flex gap-6 group">
                  <div className="text-4xl md:text-5xl font-black text-slate-100 dark:text-slate-800 group-hover:text-whatsapp-teal/20 transition-colors">
                    {step.number}
                  </div>
                  <div>
                    <h4 className="text-xl font-bold mb-2">{step.title}</h4>
                    <p className="text-slate-500 dark:text-slate-400 leading-relaxed">
                      {step.description}
                    </p>
                  </div>
                </div>
              ))}
            </div>
          </div>

          <div className="lg:w-1/2 relative">
            <div className="whatsapp-gradient absolute -inset-4 rounded-[3rem] blur-2xl opacity-10 animate-pulse"></div>
            <div className="relative bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 rounded-[2.5rem] p-4 shadow-2xl">
              <img
                src="https://images.unsplash.com/photo-1460925895917-afdab827c52f?auto=format&fit=crop&q=80&w=800"
                alt="Web Generation Dashboard"
                className="rounded-[2rem] w-full h-auto"
              />
            </div>
          </div>
        </div>
      </div>
    </section>
  );
};

export default DemoSteps;
