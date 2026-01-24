
import React from 'react';
import { useAuth } from '../context/AuthContext';
import { MOCK_RESOURCES } from '../constants';
import { Category, Resource } from '../types';
import { Search, Copy, Download, Tag, Calendar } from 'lucide-react';

const ResourcesPage: React.FC = () => {
  const { user } = useAuth();
  const [searchTerm, setSearchTerm] = React.useState('');
  const [selectedCategory, setSelectedCategory] = React.useState<Category | 'All'>('All');

  const filteredResources = MOCK_RESOURCES.filter(res => {
    const matchesSearch = res.title.toLowerCase().includes(searchTerm.toLowerCase()) || 
                         res.description.toLowerCase().includes(searchTerm.toLowerCase());
    const matchesCategory = selectedCategory === 'All' || res.category === selectedCategory;
    return matchesSearch && matchesCategory;
  });

  const handleAction = (res: Resource) => {
    // All resources are now free - no subscription check needed
    if (res.snippet) {
      navigator.clipboard.writeText(res.snippet);
      alert('Code snippet copied to clipboard!');
    } else {
      alert('Download started...');
    }
  };

  return (
    <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-10 min-h-screen bg-black">
      <div className="flex flex-col md:flex-row md:items-center justify-between gap-6 mb-10">
        <div>
          <h1 className="text-3xl font-bold text-white tracking-tight">Resource Library</h1>
          <p className="text-zinc-500 mt-1">Free professional tools for Nigerian student projects.</p>
        </div>

        <div className="flex flex-col sm:flex-row gap-4">
          <div className="relative">
            <Search className="absolute left-3 top-1/2 -translate-y-1/2 text-zinc-500 w-4 h-4" />
            <input
              type="text"
              placeholder="Search resources..."
              className="pl-10 pr-4 py-2 bg-zinc-900 border border-zinc-800 rounded-lg text-white focus:ring-2 focus:ring-green-500 outline-none w-full sm:w-64"
              value={searchTerm}
              onChange={(e) => setSearchTerm(e.target.value)}
            />
          </div>
          <select
            className="bg-zinc-900 border border-zinc-800 text-zinc-300 rounded-lg px-4 py-2 outline-none focus:ring-2 focus:ring-green-500"
            value={selectedCategory}
            onChange={(e) => setSelectedCategory(e.target.value as any)}
          >
            <option value="All">All Categories</option>
            {Object.values(Category).map(cat => (
              <option key={cat} value={cat}>{cat}</option>
            ))}
          </select>
        </div>
      </div>

      {/* Free Access Banner */}
      <div className="bg-green-500/10 border border-green-500/20 rounded-lg p-4 mb-8">
        <div className="flex items-center gap-2 text-green-400">
          <span className="text-lg">🎉</span>
          <span className="font-bold">All Resources Are FREE!</span>
        </div>
        <p className="text-green-300 text-sm mt-1">
          No subscription required. Download and use all templates for your projects.
        </p>
      </div>

      <div className="grid md:grid-cols-2 lg:grid-cols-3 gap-6">
        {filteredResources.map((res) => (
          <div key={res.id} className="bg-zinc-900 rounded-2xl border border-zinc-800 overflow-hidden flex flex-col hover:border-zinc-700 transition-all group">
            <div className="p-6 flex-grow">
              <div className="flex justify-between items-start mb-4">
                <span className="px-2 py-1 bg-green-500/10 text-green-500 rounded text-[10px] font-bold uppercase tracking-widest border border-green-500/20">
                  {res.tech}
                </span>
                <span className="px-2 py-1 bg-green-500/10 text-green-500 rounded text-[10px] font-bold uppercase tracking-widest border border-green-500/20">
                  FREE
                </span>
              </div>
              <h3 className="text-xl font-bold mb-2 text-white group-hover:text-green-500 transition-colors">{res.title}</h3>
              <p className="text-zinc-400 text-sm mb-6 leading-relaxed">
                {res.description}
              </p>
              
              <div className="flex flex-wrap gap-4 text-xs text-zinc-500">
                <div className="flex items-center gap-1">
                  <Tag className="w-3 h-3" />
                  {res.category}
                </div>
                <div className="flex items-center gap-1">
                  <Calendar className="w-3 h-3" />
                  {res.dateAdded}
                </div>
              </div>
            </div>
            
            <div className="px-6 py-4 bg-zinc-950/50 border-t border-zinc-800 flex justify-between items-center">
              <button
                onClick={() => handleAction(res)}
                className="flex items-center gap-2 text-sm font-bold text-green-500 hover:text-green-400 transition-colors"
              >
                {res.snippet ? <><Copy className="w-4 h-4" /> Copy Snippet</> : <><Download className="w-4 h-4" /> Download Files</>}
              </button>
              <span className="text-[10px] bg-green-500/10 text-green-500 px-2 py-0.5 rounded-full font-bold uppercase border border-green-500/20">
                FREE
              </span>
            </div>
          </div>
        ))}
      </div>

      {filteredResources.length === 0 && (
        <div className="text-center py-20">
          <p className="text-zinc-600">No resources found matching your search.</p>
        </div>
      )}
    </div>
  );
};

export default ResourcesPage;
