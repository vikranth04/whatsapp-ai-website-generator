import React from 'react';
import { Zap, Layout, Globe, Cpu, Palette, Search } from 'lucide-react';

const FeatureCard = ({ icon: Icon, title, description }) => (
  <div className="p-8 rounded-3xl bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 hover:border-whatsapp-teal dark:hover:border-whatsapp-teal transition-all group shadow-sm hover:shadow-xl">
    <div className="w-12 h-12 rounded-2xl bg-slate-50 dark:bg-slate-800 flex items-center justify-center text-whatsapp-teal mb-6 group-hover:scale-110 transition-transform">
      <Icon className="w-6 h-6" />
    </div>
    <h3 className="text-xl font-bold mb-3">{title}</h3>
    <p className="text-slate-500 dark:text-slate-400 text-sm leading-relaxed">
      {description}
    </p>
  </div>
);

const Features = () => {
  const features = [
    {
      icon: Cpu,
      title: "AI-Powered Generation",
      description: "Advanced LLMs process your natural language prompts to understand business context and requirements instantly."
    },
    {
      icon: Layout,
      title: "Modern UI Components",
      description: "Generates clean, responsive React components styled with Tailwind CSS, following the latest design trends."
    },
    {
      icon: Zap,
      title: "Instant Deployment",
      description: "Your website is structured, generated, and ready for local preview in under 15 seconds."
    },
    {
      icon: Globe,
      title: "SEO Optimized",
      description: "Automatically includes meta tags, descriptions, and semantic HTML to ensure your site is search-engine friendly."
    },
    {
      icon: Palette,
      title: "Custom Themes",
      description: "Intelligently selects color palettes and typography that match your brand's personality and industry."
    },
    {
      icon: Search,
      title: "Smart Content",
      description: "Crafts professional copy, hero headings, and call-to-action text tailored specifically to your business niche."
    }
  ];

  return (
    <section id="features" className="py-20 px-4">
      <div className="max-w-7xl mx-auto">
        <div className="text-center mb-16">
          <h2 className="text-3xl md:text-5xl font-bold mb-4">Powerful Features</h2>
          <p className="text-slate-500 max-w-2xl mx-auto">
            Everything you need to go from a simple idea to a fully functional website in seconds.
          </p>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8">
          {features.map((feature, idx) => (
            <FeatureCard key={idx} {...feature} />
          ))}
        </div>
      </div>
    </section>
  );
};

export default Features;
