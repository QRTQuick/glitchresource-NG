
import React from 'react';
import { Link } from 'react-router-dom';
import { CheckCircle, Code, Smartphone, Zap, Star } from 'lucide-react';

const LandingPage: React.FC = () => {
  return (
    <div className="flex flex-col min-h-screen bg-black">
      {/* Hero Section */}
      <section className="relative pt-20 pb-32 overflow-hidden">
        {/* Background glow effects */}
        <div className="absolute top-0 left-1/2 -translate-x-1/2 w-full h-full max-w-4xl pointer-events-none opacity-20">
            <div className="absolute top-[-10%] left-[-10%] w-[50%] h-[50%] bg-green-500 rounded-full blur-[120px]"></div>
            <div className="absolute bottom-[20%] right-[-10%] w-[40%] h-[40%] bg-orange-500 rounded-full blur-[120px]"></div>
        </div>

        <div className="relative max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 text-center">
          <div className="inline-block px-4 py-1.5 mb-8 rounded-full bg-zinc-900 border border-zinc-800 text-green-500 text-xs font-bold uppercase tracking-widest animate-pulse">
            🎉 Now 100% FREE for Students!
          </div>
          <h1 className="text-5xl md:text-7xl font-extrabold text-white tracking-tight mb-8">
            Build Clean. <br />
            <span className="text-transparent bg-clip-text bg-gradient-to-r from-green-400 to-green-600">Build Better.</span>
          </h1>
          <p className="text-xl text-zinc-400 max-w-3xl mx-auto mb-12 leading-relaxed">
            Professional project templates, clean UI components, and robust backend boilerplates. 
            Completely FREE for Nigerian students learning React, Python, and Android.
          </p>
          <div className="flex flex-col sm:flex-row justify-center gap-6">
            <Link
              to="/signup"
              className="bg-green-600 text-white px-10 py-4 rounded-xl text-lg font-bold hover:bg-green-500 transition-all shadow-xl shadow-green-900/40"
            >
              Get Free Access
            </Link>
            <Link
              to="/resources"
              className="bg-zinc-900 text-white border border-zinc-800 px-10 py-4 rounded-xl text-lg font-bold hover:bg-zinc-800 transition-all"
            >
              Browse Library
            </Link>
          </div>
        </div>
      </section>

      {/* Features */}
      <section className="py-24 bg-zinc-950 border-y border-zinc-900">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="text-center mb-16">
            <h2 className="text-3xl font-bold text-white">Everything you need to ship</h2>
            <p className="text-zinc-500 mt-4">Standardized resources that save you weeks of research - completely free!</p>
          </div>
          <div className="grid md:grid-cols-3 gap-8">
            <div className="group bg-zinc-900 p-8 rounded-2xl border border-zinc-800 hover:border-green-500/50 transition-all">
              <div className="w-12 h-12 bg-green-500/10 rounded-lg flex items-center justify-center mb-6 group-hover:scale-110 transition-transform">
                <Code className="text-green-500 w-6 h-6" />
              </div>
              <h3 className="text-xl font-bold mb-3 text-white">React UI Library</h3>
              <p className="text-zinc-400">Copy-paste responsive components, navigation bars, and data-dense dashboards.</p>
            </div>
            <div className="group bg-zinc-900 p-8 rounded-2xl border border-zinc-800 hover:border-orange-500/50 transition-all">
              <div className="w-12 h-12 bg-orange-500/10 rounded-lg flex items-center justify-center mb-6 group-hover:scale-110 transition-transform">
                <Zap className="text-orange-500 w-6 h-6" />
              </div>
              <h3 className="text-xl font-bold mb-3 text-orange-500">Backend Boilerplates</h3>
              <p className="text-zinc-400">FastAPI and Flask templates with JWT auth, database configs, and API structures.</p>
            </div>
            <div className="group bg-zinc-900 p-8 rounded-2xl border border-zinc-800 hover:border-white/20 transition-all">
              <div className="w-12 h-12 bg-white/10 rounded-lg flex items-center justify-center mb-6 group-hover:scale-110 transition-transform">
                <Smartphone className="text-white w-6 h-6" />
              </div>
              <h3 className="text-xl font-bold mb-3 text-white">Android Starters</h3>
              <p className="text-zinc-400">Clean architecture examples in Java. No more messy code in your student projects.</p>
            </div>
          </div>
        </div>
      </section>

      {/* Free Access Section */}
      <section id="pricing" className="py-24">
        <div className="max-w-3xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="bg-zinc-900 rounded-3xl p-8 md:p-12 border border-zinc-800 text-center relative overflow-hidden">
            <div className="absolute top-0 right-0 w-64 h-64 bg-green-500/5 -mr-32 -mt-32 rounded-full blur-3xl"></div>
            <Star className="w-16 h-16 text-green-500 mx-auto mb-6" />
            <h2 className="text-3xl font-bold mb-4 text-white">100% Free Access</h2>
            <div className="text-5xl font-extrabold mb-4 text-green-500">₦0</div>
            <p className="text-zinc-400 mb-8">All resources are completely free for Nigerian students. No hidden costs!</p>
            <ul className="text-left space-y-4 mb-10 max-w-xs mx-auto">
              {[
                'Full Resource Library',
                'UI Templates & Icons',
                'Backend Boilerplates',
                'Android Starter Projects',
                'New Resources Monthly',
                'No Age Restrictions',
                'No Payment Required'
              ].map((feature) => (
                <li key={feature} className="flex items-center gap-3 text-zinc-300">
                  <CheckCircle className="w-5 h-5 text-green-500" />
                  <span>{feature}</span>
                </li>
              ))}
            </ul>
            <Link
              to="/signup"
              className="inline-block bg-green-600 text-white px-10 py-4 rounded-xl font-bold hover:bg-green-500 transition-colors w-full shadow-lg shadow-green-900/20"
            >
              Start Building for FREE
            </Link>
            <p className="text-xs text-zinc-500 mt-4">
              🇳🇬 Built specifically for Nigerian tech students
            </p>
          </div>
        </div>
      </section>
    </div>
  );
};

export default LandingPage;
