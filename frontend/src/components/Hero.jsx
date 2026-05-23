import React from 'react';

const Hero = () => {
  return (
    <div className="relative pt-32 pb-20 px-4 overflow-hidden">
      {/* Background blobs */}
      <div className="absolute top-0 -left-4 w-72 h-72 bg-whatsapp-light/10 rounded-full blur-3xl -z-10 animate-pulse-slow"></div>
      <div className="absolute top-20 -right-4 w-72 h-72 bg-whatsapp-teal/10 rounded-full blur-3xl -z-10 animate-pulse-slow" style={{ animationDelay: '1.5s' }}></div>

      <div className="max-w-4xl mx-auto text-center">
        <h1 className="text-4xl md:text-6xl font-extrabold tracking-tight mb-6">
          <span className="text-whatsapp-teal">WhatsApp AI</span> Website Generator
        </h1>
      </div>
    </div>
  );
};

export default Hero;
