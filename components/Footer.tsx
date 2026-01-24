
import React from 'react';
import { APP_NAME } from '../constants';

const Footer: React.FC = () => {
  return (
    <footer className="bg-black text-white py-16 border-t border-zinc-900">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="flex flex-col md:flex-row justify-between items-center gap-8">
          <div>
            <div className="text-2xl font-bold tracking-tight mb-2 group">
              glitch<span className="text-green-500 group-hover:text-green-400 transition-colors">resource</span><span className="text-orange-500">-NG</span>
            </div>
            <p className="text-zinc-500 text-sm max-w-sm">
              Empowering Nigerian tech students with professional development resources and structured boilerplates.
            </p>
          </div>
          <div className="text-center md:text-right">
            <p className="text-zinc-600 text-sm mb-4">
              &copy; {new Date().getFullYear()} {APP_NAME}. All rights reserved.
            </p>
            <div className="flex justify-center md:justify-end gap-6 text-zinc-500 text-xs uppercase font-bold tracking-widest">
              <a href="#" className="hover:text-green-500 transition-colors">Privacy</a>
              <a href="#" className="hover:text-orange-500 transition-colors">Terms</a>
              <a href="#" className="hover:text-green-500 transition-colors">Contact</a>
            </div>
          </div>
        </div>
      </div>
    </footer>
  );
};

export default Footer;
