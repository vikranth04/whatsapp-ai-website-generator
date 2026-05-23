import React, { useState } from 'react';
import { Send } from 'lucide-react';

const PromptBox = ({ onGenerate, isLoading }) => {
  const [prompt, setPrompt] = useState('');

  const handleSubmit = (e) => {
    e.preventDefault();
    if (prompt.trim() && !isLoading) {
      onGenerate(prompt);
    }
  };

  const examples = [
    "Modern Italian restaurant called Bella Vista with a gold theme",
    "Portfolio for a freelance photographer with a minimalist dark style",
    "SaaS landing page for a task management tool named Flow"
  ];

  return (
    <div className="max-w-3xl mx-auto px-4 mb-20">
      <div className="bg-white dark:bg-slate-900 rounded-3xl shadow-xl border border-slate-200 dark:border-slate-800 overflow-hidden">
        {/* Chat Header style */}
        <div className="bg-slate-50 dark:bg-slate-800/50 px-6 py-3 border-b border-slate-200 dark:border-slate-800 flex items-center justify-between">
          <div className="flex items-center gap-3">
            <div className="w-10 h-10 rounded-full whatsapp-gradient flex items-center justify-center text-white font-bold">
              AI
            </div>
            <div>
              <h3 className="font-semibold text-sm">Website Generator</h3>
              <p className="text-xs text-whatsapp-teal">Online | Ready to build</p>
            </div>
          </div>
        </div>

        {/* Input Area */}
        <form onSubmit={handleSubmit} className="p-4 bg-slate-50 dark:bg-slate-900">
          <div className="relative flex items-end gap-2 bg-white dark:bg-slate-800 rounded-2xl p-2 shadow-sm border border-slate-200 dark:border-slate-700">

            <textarea
              value={prompt}
              onChange={(e) => setPrompt(e.target.value)}
              placeholder="Describe the website you want to build..."
              className="flex-1 bg-transparent border-none focus:ring-0 py-2 px-3 resize-none max-h-32 min-h-[44px] text-sm"
              rows={1}
              disabled={isLoading}
              onKeyDown={(e) => {
                if (e.key === 'Enter' && !e.shiftKey) {
                  e.preventDefault();
                  handleSubmit(e);
                }
              }}
            />

            <button
              type="submit"
              disabled={!prompt.trim() || isLoading}
              className={`p-3 rounded-xl transition-all ${
                prompt.trim() && !isLoading
                  ? 'whatsapp-gradient text-white shadow-lg scale-100 hover:scale-105 active:scale-95'
                  : 'bg-slate-200 dark:bg-slate-700 text-slate-400 cursor-not-allowed'
              }`}
            >
              <Send className="w-5 h-5" />
            </button>
          </div>
        </form>

        {/* Examples */}
        <div className="px-6 py-4 bg-white dark:bg-slate-900">
          <p className="text-xs text-slate-400 mb-3 uppercase tracking-wider font-semibold">Try these examples:</p>
          <div className="flex flex-wrap gap-2">
            {examples.map((ex, idx) => (
              <button
                key={idx}
                type="button"
                onClick={() => setPrompt(ex)}
                className="text-xs px-3 py-1.5 rounded-full border border-slate-200 dark:border-slate-800 hover:border-whatsapp-teal hover:text-whatsapp-teal transition-colors bg-slate-50 dark:bg-slate-800/50"
              >
                {ex}
              </button>
            ))}
          </div>
        </div>
      </div>
    </div>
  );
};

export default PromptBox;
