
import React from 'react';
import { useAuth } from '../context/AuthContext';
import { Link } from 'react-router-dom';
import { Layout, ShieldCheck, Download, Plus, CreditCard } from 'lucide-react';
import { PRICING_LABEL } from '../constants';
import PaystackPayment from '../components/PaystackPayment';

const Dashboard: React.FC = () => {
  const { user } = useAuth();
  const [showPayment, setShowPayment] = React.useState(false);
  const [paymentMessage, setPaymentMessage] = React.useState('');

  const handlePaymentSuccess = () => {
    setShowPayment(false);
    setPaymentMessage('Payment successful! Your subscription is now active.');
    // Refresh user data
    window.location.reload();
  };

  const handlePaymentError = (error: string) => {
    setPaymentMessage(`Payment failed: ${error}`);
  };

  return (
    <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-10 min-h-screen bg-black">
      <div className="mb-10">
        <h1 className="text-3xl font-bold text-white tracking-tight">Welcome back, {user?.fullName}!</h1>
        <p className="text-zinc-500 mt-2">Manage your subscription and explore your resources.</p>
      </div>

      {paymentMessage && (
        <div className={`mb-6 p-4 rounded-lg ${
          paymentMessage.includes('successful') 
            ? 'bg-green-500/10 border border-green-500/20 text-green-400' 
            : 'bg-red-500/10 border border-red-500/20 text-red-400'
        }`}>
          {paymentMessage}
        </div>
      )}

      <div className="grid md:grid-cols-3 gap-8">
        {/* Subscription Card */}
        <div className="md:col-span-1">
          {!showPayment ? (
            <div className="bg-zinc-900 rounded-2xl border border-zinc-800 p-6 relative overflow-hidden">
              <div className="absolute top-0 right-0 w-24 h-24 bg-green-500/5 -mr-12 -mt-12 rounded-full blur-2xl"></div>
              <h2 className="text-lg font-bold mb-4 flex items-center gap-2 text-white">
                <ShieldCheck className="w-5 h-5 text-green-500" />
                Subscription
              </h2>
              <div className={`p-4 rounded-xl mb-6 ${user?.isSubscribed ? 'bg-green-500/10 text-green-400 border border-green-500/20' : 'bg-orange-500/10 text-orange-400 border border-orange-500/20'}`}>
                <div className="font-bold text-xs uppercase tracking-widest mb-1">
                  {user?.isSubscribed ? 'Active Premium' : 'Free Account'}
                </div>
                <p className="text-sm">
                  {user?.isSubscribed 
                    ? 'Full access granted.' 
                    : 'Upgrade to access professional boilerplates.'}
                </p>
              </div>
              {!user?.isSubscribed && (
                <button
                  onClick={() => setShowPayment(true)}
                  className="w-full bg-green-600 text-white py-3 rounded-xl font-bold flex items-center justify-center gap-2 hover:bg-green-500 transition-colors shadow-lg shadow-green-900/20"
                >
                  <CreditCard className="w-4 h-4" />
                  Activate for {PRICING_LABEL}
                </button>
              )}
              {user?.isSubscribed && (
                <div className="space-y-3 pt-2">
                  <div className="flex justify-between text-sm">
                    <span className="text-zinc-500">Status</span>
                    <span className="text-green-400 font-medium">Active</span>
                  </div>
                  {user.subscriptionExpiry && (
                    <div className="flex justify-between text-sm">
                      <span className="text-zinc-500">Expires</span>
                      <span className="text-zinc-300 font-medium">
                        {new Date(user.subscriptionExpiry).toLocaleDateString()}
                      </span>
                    </div>
                  )}
                </div>
              )}
            </div>
          ) : (
            <PaystackPayment 
              onSuccess={handlePaymentSuccess}
              onError={handlePaymentError}
            />
          )}
        </div>

        {/* Quick Links */}
        <div className="md:col-span-2 space-y-8">
          <div className="grid sm:grid-cols-2 gap-4">
            <Link 
              to="/resources" 
              className="bg-zinc-900 p-6 rounded-2xl border border-zinc-800 hover:border-green-500/50 hover:bg-zinc-800/50 transition-all group"
            >
              <div className="w-10 h-10 bg-green-500/10 rounded-lg flex items-center justify-center mb-4">
                <Layout className="text-green-500 w-5 h-5" />
              </div>
              <h3 className="font-bold mb-1 text-white">UI Templates</h3>
              <p className="text-sm text-zinc-500">React components & layouts</p>
            </Link>
            <Link 
              to="/resources" 
              className="bg-zinc-900 p-6 rounded-2xl border border-zinc-800 hover:border-orange-500/50 hover:bg-zinc-800/50 transition-all group"
            >
              <div className="w-10 h-10 bg-orange-500/10 rounded-lg flex items-center justify-center mb-4">
                <Download className="text-orange-500 w-5 h-5" />
              </div>
              <h3 className="font-bold mb-1 text-orange-500">Backend Assets</h3>
              <p className="text-sm text-zinc-500">FastAPI, Flask & SQL setups</p>
            </Link>
          </div>

          <div className="bg-zinc-900 border border-zinc-800 rounded-2xl p-6 text-white relative overflow-hidden">
            <div className="absolute bottom-0 right-0 w-32 h-32 bg-orange-500/5 -mr-16 -mb-16 rounded-full blur-3xl"></div>
            <h3 className="font-bold mb-2">Need a specific resource?</h3>
            <p className="text-zinc-400 text-sm mb-4">We're constantly adding new templates. Let us know what you need for your next project.</p>
            <button className="text-green-500 font-bold text-sm flex items-center gap-1 hover:gap-2 transition-all">
              Request a Template <Plus className="w-4 h-4" />
            </button>
          </div>
        </div>
      </div>
    </div>
  );
};

export default Dashboard;
