import React from 'react';
import { ExternalLink, Copy, CheckCircle, Globe, Rocket, Loader2 } from 'lucide-react';

const ResultCard = ({ result }) => {
  const isDeploying = !result.live_url && !result.local_url;

  // Use live_url if available, otherwise fallback to local_url
  const finalUrl = result.live_url || result.local_url;

  const copyUrl = () => {
    if (finalUrl) {
      navigator.clipboard.writeText(finalUrl);
      alert('URL copied to clipboard!');
    }
  };

  return (
    <div className="max-w-2xl mx-auto px-4 py-12 animate-in fade-in zoom-in duration-500">
      <div className="bg-white dark:bg-slate-900 rounded-3xl p-8 shadow-2xl border-2 border-whatsapp-light/30 relative overflow-hidden">
        {/* Success Banner */}
        <div className="absolute top-0 left-0 w-full h-2 whatsapp-gradient"></div>

        <div className="flex flex-col items-center text-center mb-8">
          <div className="w-16 h-16 bg-whatsapp-light/10 text-whatsapp-teal rounded-full flex items-center justify-center mb-4">
            <CheckCircle className="w-10 h-10" />
          </div>
          <h2 className="text-2xl font-bold">Website Ready!</h2>
          <p className="text-slate-500">
            Your dynamic AI-generated website is ready for preview.
          </p>
        </div>

        <div className="space-y-6">
          {/* URL Section */}
          <div className={`rounded-2xl p-6 border-2 transition-all ${
            isDeploying
              ? 'bg-slate-50 dark:bg-slate-800 border-slate-200 animate-pulse'
              : 'bg-whatsapp-light/5 dark:bg-whatsapp-light/10 border-whatsapp-light/20 shadow-inner'
          }`}>
            <label className={`text-xs font-bold uppercase tracking-widest mb-2 block ${
              isDeploying ? 'text-slate-400' : 'text-whatsapp-teal'
            }`}>
              {result.live_url.includes('netlify.app') ? 'Live Hosted URL' : 'Instant Local Preview'}
            </label>
            <div className="flex items-center justify-between gap-4">
              {isDeploying ? (
                <div className="flex items-center gap-2 text-slate-400 font-medium italic">
                  <Loader2 className="w-4 h-4 animate-spin" />
                  Generating links...
                </div>
              ) : (
                <a
                  href={finalUrl}
                  target="_blank"
                  rel="noopener noreferrer"
                  className="text-lg font-bold text-slate-800 dark:text-white underline decoration-whatsapp-teal decoration-2 underline-offset-4 break-all hover:text-whatsapp-teal transition-colors"
                >
                  {finalUrl}
                </a>
              )}
              {!isDeploying && (
                <button
                  onClick={copyUrl}
                  className="p-3 hover:bg-whatsapp-light/20 rounded-xl transition-colors flex-shrink-0 text-whatsapp-teal"
                  title="Copy URL"
                >
                  <Copy className="w-5 h-5" />
                </button>
              )}
            </div>
          </div>

          <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
            <div className="bg-slate-50 dark:bg-slate-800/50 rounded-2xl p-4 border border-slate-200 dark:border-slate-700 flex flex-col items-center justify-center text-center">
              <Globe className="w-6 h-6 text-slate-400 mb-2" />
              <span className="text-xs font-bold text-slate-400 uppercase">Type</span>
              <span className="font-semibold capitalize">{result.website_type}</span>
            </div>
            <div className="bg-slate-50 dark:bg-slate-800/50 rounded-2xl p-4 border border-slate-200 dark:border-slate-700 flex flex-col items-center justify-center text-center">
              <Rocket className="w-6 h-6 text-whatsapp-teal mb-2" />
              <span className="text-xs font-bold text-slate-400 uppercase">Status</span>
              <span className="font-semibold text-whatsapp-teal">Active & Live</span>
            </div>
          </div>

          <div className="flex flex-col gap-3 pt-4">
            <button
              disabled={isDeploying}
              className={`w-full font-bold py-4 rounded-2xl shadow-lg transition-all flex items-center justify-center gap-2 group ${
                isDeploying
                  ? 'bg-slate-200 dark:bg-slate-800 text-slate-400 cursor-not-allowed'
                  : 'whatsapp-gradient text-white hover:shadow-whatsapp-light/40 hover:scale-[1.02] active:scale-[0.98]'
              }`}
              onClick={() => finalUrl && window.open(finalUrl, '_blank')}
            >
              {isDeploying ? 'Processing...' : 'Visit Website'}
              {!isDeploying && <ExternalLink className="w-5 h-5 group-hover:translate-x-1 group-hover:-translate-y-1 transition-transform" />}
            </button>
          </div>
        </div>
      </div>
    </div>
  );
};

export default ResultCard;
