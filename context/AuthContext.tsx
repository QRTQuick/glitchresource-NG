
import React, { createContext, useContext, useState, useEffect } from 'react';
import { User, AuthState } from '../types';
import { apiClient } from '../utils/api';

interface AuthContextType extends AuthState {
  login: (email: string, password: string) => Promise<{ success: boolean; error?: string }>;
  signup: (email: string, name: string, password: string) => Promise<{ success: boolean; error?: string }>;
  logout: () => void;
  subscribe: () => Promise<{ success: boolean; error?: string }>;
}

const AuthContext = createContext<AuthContextType | undefined>(undefined);

export const AuthProvider: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  const [state, setState] = useState<AuthState>({
    user: null,
    isAuthenticated: false,
    isLoading: true,
  });

  useEffect(() => {
    const initializeAuth = async () => {
      const storedUser = localStorage.getItem('gr_user');
      const token = localStorage.getItem('gr_token');
      
      if (storedUser && token) {
        try {
          // Verify token is still valid by fetching current user
          const response = await apiClient.getCurrentUser();
          if (response.data) {
            const user: User = {
              id: response.data.id,
              email: response.data.email,
              fullName: response.data.full_name,
              isSubscribed: response.data.is_subscribed,
              subscriptionExpiry: response.data.subscription_expires,
              role: response.data.role as 'student' | 'admin',
            };
            setState({
              user,
              isAuthenticated: true,
              isLoading: false,
            });
          } else {
            // Token invalid, clear storage
            localStorage.removeItem('gr_user');
            localStorage.removeItem('gr_token');
            setState(prev => ({ ...prev, isLoading: false }));
          }
        } catch (error) {
          // Network error or token invalid
          localStorage.removeItem('gr_user');
          localStorage.removeItem('gr_token');
          setState(prev => ({ ...prev, isLoading: false }));
        }
      } else {
        setState(prev => ({ ...prev, isLoading: false }));
      }
    };

    initializeAuth();
  }, []);

  const login = async (email: string, password: string) => {
    try {
      const response = await apiClient.login({ email, password });
      
      if (response.data) {
        const user: User = {
          id: response.data.user.id,
          email: response.data.user.email,
          fullName: response.data.user.full_name,
          isSubscribed: response.data.user.is_subscribed,
          subscriptionExpiry: response.data.user.subscription_expires,
          role: response.data.user.role as 'student' | 'admin',
        };
        
        setState({ user, isAuthenticated: true, isLoading: false });
        return { success: true };
      } else {
        return { success: false, error: response.error || 'Login failed' };
      }
    } catch (error) {
      return { success: false, error: 'Network error. Please try again.' };
    }
  };

  const signup = async (email: string, full_name: string, password: string) => {
    try {
      const response = await apiClient.signup({ email, full_name, password });
      
      if (response.data) {
        const user: User = {
          id: response.data.user.id,
          email: response.data.user.email,
          fullName: response.data.user.full_name,
          isSubscribed: response.data.user.is_subscribed,
          subscriptionExpiry: response.data.user.subscription_expires,
          role: response.data.user.role as 'student' | 'admin',
        };
        
        setState({ user, isAuthenticated: true, isLoading: false });
        return { success: true };
      } else {
        return { success: false, error: response.error || 'Signup failed' };
      }
    } catch (error) {
      return { success: false, error: 'Network error. Please try again.' };
    }
  };

  const logout = () => {
    apiClient.logout();
    setState({ user: null, isAuthenticated: false, isLoading: false });
  };

  const subscribe = async () => {
    try {
      const response = await apiClient.initializePayment();
      
      if (response.data && response.data.data.authorization_url) {
        // Redirect to Paystack payment page
        window.location.href = response.data.data.authorization_url;
        return { success: true };
      } else {
        return { success: false, error: response.error || 'Payment initialization failed' };
      }
    } catch (error) {
      return { success: false, error: 'Network error. Please try again.' };
    }
  };

  return (
    <AuthContext.Provider value={{ ...state, login, signup, logout, subscribe }}>
      {children}
    </AuthContext.Provider>
  );
};

export const useAuth = () => {
  const context = useContext(AuthContext);
  if (context === undefined) {
    throw new Error('useAuth must be used within an AuthProvider');
  }
  return context;
};
