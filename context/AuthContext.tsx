
import React, { createContext, useContext, useState, useEffect } from 'react';
import { User, AuthState } from '../types';

interface AuthContextType extends AuthState {
  login: (email: string) => Promise<void>;
  signup: (email: string, name: string) => Promise<void>;
  logout: () => void;
  subscribe: () => Promise<void>;
}

const AuthContext = createContext<AuthContextType | undefined>(undefined);

export const AuthProvider: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  const [state, setState] = useState<AuthState>({
    user: null,
    isAuthenticated: false,
    isLoading: true,
  });

  useEffect(() => {
    const storedUser = localStorage.getItem('gr_user');
    if (storedUser) {
      setState({
        user: JSON.parse(storedUser),
        isAuthenticated: true,
        isLoading: false,
      });
    } else {
      setState(prev => ({ ...prev, isLoading: false }));
    }
  }, []);

  const login = async (email: string) => {
    // Simulating API call
    const mockUser: User = {
      id: 'usr_1',
      email,
      fullName: 'John Student',
      isSubscribed: localStorage.getItem('isSubscribed') === 'true',
      role: email.includes('admin') ? 'admin' : 'student',
    };
    localStorage.setItem('gr_user', JSON.stringify(mockUser));
    setState({ user: mockUser, isAuthenticated: true, isLoading: false });
  };

  const signup = async (email: string, name: string) => {
    const mockUser: User = {
      id: 'usr_' + Date.now(),
      email,
      fullName: name,
      isSubscribed: false,
      role: 'student',
    };
    localStorage.setItem('gr_user', JSON.stringify(mockUser));
    setState({ user: mockUser, isAuthenticated: true, isLoading: false });
  };

  const logout = () => {
    localStorage.removeItem('gr_user');
    setState({ user: null, isAuthenticated: false, isLoading: false });
  };

  const subscribe = async () => {
    if (state.user) {
      const updatedUser = { ...state.user, isSubscribed: true };
      localStorage.setItem('isSubscribed', 'true');
      localStorage.setItem('gr_user', JSON.stringify(updatedUser));
      setState(prev => ({ ...prev, user: updatedUser }));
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
