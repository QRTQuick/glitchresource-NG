const API_BASE_URL = process.env.NODE_ENV === 'production' 
  ? 'https://your-replit-url.replit.app/api'
  : 'http://localhost:8000/api';

export interface ApiResponse<T> {
  data?: T;
  error?: string;
  message?: string;
}

export interface LoginRequest {
  email: string;
  password: string;
}

export interface SignupRequest {
  email: string;
  full_name: string;
  password: string;
}

export interface AuthResponse {
  access_token: string;
  token_type: string;
  user: {
    id: string;
    email: string;
    full_name: string;
    role: string;
    is_subscribed: boolean;
    subscription_expires?: string;
  };
}

export interface Resource {
  id: string;
  title: string;
  description: string;
  tech_tag: string;
  category: string;
  snippet?: string;
  download_url?: string;
  is_active: boolean;
  created_at: string;
}

export interface PaymentInitResponse {
  status: string;
  data: {
    authorization_url: string;
    access_code: string;
    reference: string;
  };
}

class ApiClient {
  private baseUrl: string;
  private token: string | null = null;

  constructor() {
    this.baseUrl = API_BASE_URL;
    this.token = localStorage.getItem('gr_token');
  }

  private async request<T>(
    endpoint: string,
    options: RequestInit = {}
  ): Promise<ApiResponse<T>> {
    const url = `${this.baseUrl}${endpoint}`;
    const headers: HeadersInit = {
      'Content-Type': 'application/json',
      ...options.headers,
    };

    if (this.token) {
      headers.Authorization = `Bearer ${this.token}`;
    }

    try {
      const response = await fetch(url, {
        ...options,
        headers,
      });

      const data = await response.json();

      if (!response.ok) {
        return { error: data.detail || 'An error occurred' };
      }

      return { data };
    } catch (error) {
      return { error: 'Network error. Please check your connection.' };
    }
  }

  // Authentication
  async login(credentials: LoginRequest): Promise<ApiResponse<AuthResponse>> {
    const response = await this.request<AuthResponse>('/auth/login', {
      method: 'POST',
      body: JSON.stringify(credentials),
    });

    if (response.data) {
      this.token = response.data.access_token;
      localStorage.setItem('gr_token', this.token);
      localStorage.setItem('gr_user', JSON.stringify(response.data.user));
    }

    return response;
  }

  async signup(userData: SignupRequest): Promise<ApiResponse<AuthResponse>> {
    const response = await this.request<AuthResponse>('/auth/signup', {
      method: 'POST',
      body: JSON.stringify(userData),
    });

    if (response.data) {
      this.token = response.data.access_token;
      localStorage.setItem('gr_token', this.token);
      localStorage.setItem('gr_user', JSON.stringify(response.data.user));
    }

    return response;
  }

  logout() {
    this.token = null;
    localStorage.removeItem('gr_token');
    localStorage.removeItem('gr_user');
  }

  // Resources
  async getResources(params?: {
    category?: string;
    tech_tag?: string;
    search?: string;
  }): Promise<ApiResponse<Resource[]>> {
    const searchParams = new URLSearchParams();
    if (params?.category) searchParams.append('category', params.category);
    if (params?.tech_tag) searchParams.append('tech_tag', params.tech_tag);
    if (params?.search) searchParams.append('search', params.search);

    const query = searchParams.toString();
    return this.request<Resource[]>(`/resources${query ? `?${query}` : ''}`);
  }

  async getResource(id: string): Promise<ApiResponse<Resource>> {
    return this.request<Resource>(`/resources/${id}`);
  }

  async getResourceContent(id: string): Promise<ApiResponse<{
    id: string;
    title: string;
    snippet?: string;
    download_url?: string;
    file_path?: string;
  }>> {
    return this.request(`/resources/${id}/content`);
  }

  // Payments
  async initializePayment(): Promise<ApiResponse<PaymentInitResponse>> {
    return this.request<PaymentInitResponse>('/payments/initialize', {
      method: 'POST',
    });
  }

  async verifyPayment(reference: string): Promise<ApiResponse<{
    status: string;
    message: string;
    subscription?: {
      start_date: string;
      end_date: string;
      is_active: boolean;
    };
  }>> {
    return this.request('/payments/verify', {
      method: 'POST',
      body: JSON.stringify({ reference }),
    });
  }

  // User
  async getCurrentUser(): Promise<ApiResponse<{
    id: string;
    email: string;
    full_name: string;
    role: string;
    is_subscribed: boolean;
    subscription_expires?: string;
  }>> {
    return this.request('/users/me');
  }

  async getSubscriptionStatus(): Promise<ApiResponse<{
    is_subscribed: boolean;
    status: string;
    start_date?: string;
    end_date?: string;
    days_remaining?: number;
    message: string;
  }>> {
    return this.request('/users/subscription-status');
  }

  // Admin
  async getAdminStats(): Promise<ApiResponse<{
    total_users: number;
    paid_users: number;
    total_resources: number;
    monthly_revenue: number;
  }>> {
    return this.request('/admin/stats');
  }

  async getAllUsers(): Promise<ApiResponse<Array<{
    id: string;
    email: string;
    full_name: string;
    is_subscribed: boolean;
    subscription_expires?: string;
    created_at: string;
  }>>> {
    return this.request('/admin/users');
  }
}

export const apiClient = new ApiClient();