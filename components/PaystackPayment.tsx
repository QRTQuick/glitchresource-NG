import React, { useState } from 'react';
import { useAuth } from '../context/AuthContext';
import { CreditCard, Loader } from 'lucide-react';
import { PRICING_LABEL } from '../constants';

interface PaystackPaymentProps {
  onSuccess?: () => void;
  onError?: (error: string) => void;
}

const PaystackPayment: React.FC<PaystackPaymentProps> = ({ onSuccess, onError }) => {
  const [isProcessing, setIsProcessing] = useState(false);
  const { user, subscribe } = useAuth();

  const handlePayment = async () => {
    if (!user) {
      onError?.('Please login to continue');
      return;
    }

    setIsProcessing(true);
    
    try {
      const result = await subscribe();
      
      if (result.success) {
        onSuccess?.();
      } else {
        onError?.(result.error || 'Payment failed');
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
        className="w-full bg-green-600 text-white py-3 rounded-xl font-bold hover:bg-green-500 transition-all flex items-center justify-center gap-2 shadow-lg shadow-green-900/20 disabled:opacity-50 disabled:cursor-not-allowed"
      >
        {isProcessing ? (
          <>
            <Loader className="w-5 h-5 animate-spin" />
            Processing...
          </>
        ) : (
          <>
            <CreditCard className="w-5 h-5" />
            Pay with Paystack
          </>
        )}
      </button>

      <div className="mt-4 text-center">
        <p className="text-xs text-zinc-500">
          Secure payment powered by Paystack
        </p>
        <p className="text-xs text-zinc-500 mt-1">
          Supports cards, bank transfers, and USSD
        </p>
      </div>
    </div>
  );
};

export default PaystackPayment;