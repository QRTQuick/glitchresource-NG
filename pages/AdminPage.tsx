
import React from 'react';
import { useAuth } from '../context/AuthContext';
import { MOCK_RESOURCES } from '../constants';
import { Plus, Edit, Trash2, Users, FileCode, CheckCircle, ShieldCheck } from 'lucide-react';

const AdminPage: React.FC = () => {
  const { user } = useAuth();

  if (user?.role !== 'admin') {
    return (
      <div className="flex items-center justify-center h-[70vh] bg-black">
        <div className="text-center">
          <h2 className="text-2xl font-bold text-white">Access Denied</h2>
          <p className="text-zinc-500 mt-2">Only administrators can access this section.</p>
        </div>
      </div>
    );
  }

  return (
    <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-10 min-h-screen bg-black">
      <div className="flex justify-between items-center mb-10">
        <div>
          <h1 className="text-3xl font-bold text-white tracking-tight">Admin Dashboard</h1>
          <p className="text-zinc-500 mt-1">Manage users and platform resources.</p>
        </div>
        <button className="bg-green-600 text-white px-4 py-2 rounded-lg font-bold flex items-center gap-2 hover:bg-green-500 shadow-lg shadow-green-900/20 transition-all">
          <Plus className="w-5 h-5" /> Add Resource
        </button>
      </div>

      <div className="grid md:grid-cols-4 gap-6 mb-10">
        <div className="bg-zinc-900 p-6 rounded-2xl border border-zinc-800 border-b-4 border-b-green-500">
          <div className="flex items-center gap-3 mb-2">
            <Users className="text-green-500 w-5 h-5" />
            <span className="text-zinc-500 text-xs font-bold uppercase tracking-wider">Total Users</span>
          </div>
          <div className="text-3xl font-bold text-white">1,240</div>
        </div>
        <div className="bg-zinc-900 p-6 rounded-2xl border border-zinc-800 border-b-4 border-b-orange-500">
          <div className="flex items-center gap-3 mb-2">
            <CheckCircle className="text-orange-500 w-5 h-5" />
            <span className="text-zinc-500 text-xs font-bold uppercase tracking-wider">Paid Users</span>
          </div>
          <div className="text-3xl font-bold text-white">485</div>
        </div>
        <div className="bg-zinc-900 p-6 rounded-2xl border border-zinc-800 border-b-4 border-b-green-500">
          <div className="flex items-center gap-3 mb-2">
            <FileCode className="text-green-500 w-5 h-5" />
            <span className="text-zinc-500 text-xs font-bold uppercase tracking-wider">Resources</span>
          </div>
          <div className="text-3xl font-bold text-white">{MOCK_RESOURCES.length}</div>
        </div>
        <div className="bg-zinc-900 p-6 rounded-2xl border border-zinc-800 border-b-4 border-b-zinc-400">
          <div className="flex items-center gap-3 mb-2">
            <ShieldCheck className="text-zinc-400 w-5 h-5" />
            <span className="text-zinc-500 text-xs font-bold uppercase tracking-wider">Monthly Rev.</span>
          </div>
          <div className="text-3xl font-bold text-white">₦727k</div>
        </div>
      </div>

      <div className="bg-zinc-900 rounded-2xl border border-zinc-800 overflow-hidden shadow-sm">
        <table className="w-full text-left">
          <thead className="bg-zinc-950/50 border-b border-zinc-800">
            <tr>
              <th className="px-6 py-4 text-xs font-bold text-zinc-500 uppercase tracking-widest">Resource Name</th>
              <th className="px-6 py-4 text-xs font-bold text-zinc-500 uppercase tracking-widest">Category</th>
              <th className="px-6 py-4 text-xs font-bold text-zinc-500 uppercase tracking-widest">Technology</th>
              <th className="px-6 py-4 text-xs font-bold text-zinc-500 uppercase tracking-widest text-right">Actions</th>
            </tr>
          </thead>
          <tbody className="divide-y divide-zinc-800/50">
            {MOCK_RESOURCES.map((res) => (
              <tr key={res.id} className="hover:bg-zinc-800/30 transition-colors">
                <td className="px-6 py-4 font-medium text-zinc-200">{res.title}</td>
                <td className="px-6 py-4 text-zinc-500 text-sm">{res.category}</td>
                <td className="px-6 py-4">
                  <span className="bg-green-500/10 text-green-500 text-[10px] px-2 py-1 rounded font-bold border border-green-500/20 uppercase">
                    {res.tech}
                  </span>
                </td>
                <td className="px-6 py-4 text-right">
                  <div className="flex items-center justify-end gap-3">
                    <button className="text-zinc-500 hover:text-green-500 transition-colors">
                      <Edit className="w-4 h-4" />
                    </button>
                    <button className="text-zinc-500 hover:text-orange-500 transition-colors">
                      <Trash2 className="w-4 h-4" />
                    </button>
                  </div>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
};

export default AdminPage;
