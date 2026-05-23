import React from 'react';
import { MessageSquareCode } from 'lucide-react';

const Footer = () => {
  return (
    <footer className="bg-white dark:bg-slate-950 pt-10 pb-10 border-t border-slate-200 dark:border-slate-800">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="flex flex-col items-center justify-center gap-6">
          <div className="flex items-center gap-2">
            <div className="whatsapp-gradient p-1.5 rounded-lg">
              <MessageSquareCode className="w-6 h-6 text-white" />
            </div>
            <span className="font-bold text-2xl bg-clip-text text-transparent bg-gradient-to-r from-whatsapp-teal to-whatsapp-light">
              WA-AI
            </span>
          </div>
          <p className="text-slate-500 dark:text-slate-400 text-sm text-center">
            Empowering entrepreneurs to go digital instantly through the power of AI.
          </p>
        </div>

        <div className="pt-8 mt-8 border-t border-slate-100 dark:border-slate-900 text-center text-slate-400 text-xs">
          <p>© 2026 WhatsApp AI Website Generator. Built with passion for INTERN.</p>
        </div>
      </div>
    </footer>
  );
};

export default Footer;
