
export enum TechTag {
  REACT = 'React',
  PYTHON = 'Python (Flask/FastAPI)',
  JAVA = 'Java (Android)',
  SQL = 'Database/SQL',
  UI = 'UI/UX'
}

export enum Category {
  UI_RESOURCES = 'UI Resources',
  BACKEND_RESOURCES = 'Backend Resources',
  MOBILE_RESOURCES = 'Mobile Resources'
}

export interface Resource {
  id: string;
  title: string;
  description: string;
  tech: TechTag;
  category: Category;
  snippet?: string;
  downloadUrl?: string;
  dateAdded: string;
}

export interface User {
  id: string;
  email: string;
  fullName: string;
  isSubscribed: boolean;
  subscriptionExpiry?: string;
  role: 'student' | 'admin';
}

export interface AuthState {
  user: User | null;
  isAuthenticated: boolean;
  isLoading: boolean;
}
