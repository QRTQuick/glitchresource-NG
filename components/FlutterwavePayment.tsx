import React, { useState } from 'react';
import { useAuth } from '../context/AuthContext';
import { CreditCard, Loader, Banknote, Smartphone } from 'lucide-react';
import { PRICING_LABEL } from '../constants';

interface FlutterwavePaymentProps {
  onSuccess?: () => void;
  onError?: (error: string) => void;
}

const FlutterwavePayment: React.FC<FlutterwavePaymentProps> = ({ onSuccess, onError }) => {
  const [isProcessing, setIsProcessing] = useState(false);
  const { user } = useAuth();

  const handlePayment = async () => {
    if (!user) {
      onError?.('Please login to continue');
      return;
    }

    setIsProcessing(true);
    
    try {
      const API_BASE_URL = process.env.NODE_ENV === 'production' 
        ? 'https://your-replit-url.replit.app/api'
        : 'http://localhost:8000/api';

      const token = localStorage.getItem('gr_token');
      
      const response = await fetch(`${API_BASE_URL}/flutterwave/initialize`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'Authorization': `Bearer ${token}`
        }
      });

      const data = await response.json();

      if (data.status === 'success' && data.data.link) {
        // Redirect to Flutterwave payment page
        window.location.href = data.data.link;
      } else {
        onError?.(data.message || 'Payment initialization failed');
      }
    } catch (error) {
      onError?.('Network error. Please try again.');
    } finally {
      setIsProcessing(false);
    }
  };

  return (
    <div className="bg-zinc-900 rounded-2xl p-6 border border-zinc-800">
      <div className="text-center mb-6">
        <h3 className="text-xl font-bold text-white mb-2">Upgrade to Premium</h3>
        <div className="text-3xl font-bold text-orange-500 mb-2">{PRICING_LABEL}</div>
        <p className="text-zinc-400 text-sm">Full access to all resources for one year</p>
      </div>

      <div className="space-y-3 mb-6">
        <div className="flex items-center gap-2 text-sm text-zinc-300">
          <div className="w-2 h-2 bg-green-500 rounded-full"></div>
          <span>React UI Templates & Components</span>
        </div>
        <div className="flex items-center gap-2 text-sm text-zinc-300">
          <div className="w-2 h-2 bg-green-500 rounded-full"></div>
          <span>FastAPI & Flask Backend Boilerplates</span>
        </div>
        <div className="flex items-center gap-2 text-sm text-zinc-300">
          <div className="w-2 h-2 bg-green-500 rounded-full"></div>
          <span>Android Clean Architecture Projects</span>
        </div>
        <div className="flex items-center gap-2 text-sm text-zinc-300">
          <div className="w-2 h-2 bg-green-500 rounded-full"></div>
          <span>Database Schemas & SQL Templates</span>
        </div>
        <div className="flex items-center gap-2 text-sm text-zinc-300">
          <div className="w-2 h-2 bg-green-500 rounded-full"></div>
          <span>New Resources Added Monthly</span>
        </div>
      </div>

      <button
        onClick={handlePayment}
        disabled={isProcessing}
        className="w-full bg-green-600 text-white py-3 rounded-xl font-bold hover:bg-green-500 transition-all flex items-center justify-center gap-2 shadow-lg shadow-green-900/20 disabled:opacity-50 disabled:cursor-not-allowed mb-4"
      >
        {isProcessing ? (
          <>
            <Loader className="w-5 h-5 animate-spin" />
            Processing...
          </>
        ) : (
          <>
            <CreditCard className="w-5 h-5" />
            Pay with Flutterwave
          </>
        )}
      </button>

      <div className="bg-zinc-800/50 rounded-lg p-3 mb-4">
        <p className="text-xs text-zinc-400 font-semibold mb-2">Student-Friendly Payment Methods:</p>
        <div className="flex items-center justify-between text-xs text-zinc-500">
          <div className="flex items-center gap-1">
            <CreditCard className="w-3 h-3" />
            <span>Cards</span>
          </div>
          <div className="flex items-center gap-1">
            <Banknote className="w-3 h-3" />
            <span>Bank Transfer</span>
          </div>
          <div className="flex items-center gap-1">
            <Smartphone className="w-3 h-3" />
            <span>USSD</span>
          </div>
        </div>
      </div>

      <div className="text-center">
        <p className="text-xs text-zinc-500">
          Secure payment powered by Flutterwave
        </p>
        <p className="text-xs text-zinc-500 mt-1">
          🇳🇬 Designed for Nigerian students
        </p>
      </div>
    </div>
  );
};

export default FlutterwavePayment;