import React from 'react';
import ThemeToggle from './ThemeToggle';
import { MessageSquareCode } from 'lucide-react';

const Navbar = ({ theme, toggleTheme }) => {
  return (
    <nav className="fixed top-0 w-full z-50 backdrop-blur-md bg-white/70 dark:bg-slate-950/70 border-b border-slate-200 dark:border-slate-800">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="flex justify-between h-16 items-center">
          <div className="flex items-center gap-2">
            <div className="whatsapp-gradient p-1.5 rounded-lg">
              <MessageSquareCode className="w-6 h-6 text-white" />
            </div>
            <span className="font-bold text-xl bg-clip-text text-transparent bg-gradient-to-r from-whatsapp-teal to-whatsapp-light">
              WA-AI
            </span>
          </div>

          <div className="flex items-center gap-4">
            <ThemeToggle theme={theme} toggleTheme={toggleTheme} />
          </div>
        </div>
      </div>
    </nav>
  );
};

export default Navbar;
