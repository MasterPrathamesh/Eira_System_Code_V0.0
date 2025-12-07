import { createContext, useState, useContext, useEffect, useReducer } from 'react';
import axios from 'axios';

const AppContext = createContext();

// Enhanced state management with therapy features
const initialTherapyState = {
  isTherapyMode: false,
  currentModality: null,
  sessionCount: 0,
  crisisLevel: 0,
  therapyStats: null,
  safetyPlan: null,
  progressData: {
    moodTrend: [],
    completedSessions: 0,
    currentStreak: 0,
    skillsLearned: []
  }
};

const therapyReducer = (state, action) => {
  switch (action.type) {
    case 'SET_THERAPY_MODE':
      return { ...state, isTherapyMode: action.payload };
    case 'SET_CURRENT_MODALITY':
      return { ...state, currentModality: action.payload };
    case 'SET_SESSION_COUNT':
      return { ...state, sessionCount: action.payload };
    case 'SET_CRISIS_LEVEL':
      return { ...state, crisisLevel: action.payload };
    case 'UPDATE_THERAPY_STATS':
      return { ...state, therapyStats: action.payload };
    case 'SET_SAFETY_PLAN':
      return { ...state, safetyPlan: action.payload };
    case 'UPDATE_PROGRESS':
      return { 
        ...state, 
        progressData: { ...state.progressData, ...action.payload }
      };
    case 'ADD_MOOD_ENTRY':
      return {
        ...state,
        progressData: {
          ...state.progressData,
          moodTrend: [...state.progressData.moodTrend.slice(-29), action.payload]
        }
      };
    case 'ADD_SKILL_LEARNED':
      return {
        ...state,
        progressData: {
          ...state.progressData,
          skillsLearned: [...state.progressData.skillsLearned, action.payload]
        }
      };
    case 'RESET_THERAPY_STATE':
      return initialTherapyState;
    default:
      return state;
  }
};

export const AppProvider = ({ children }) => {
  const API_BASE = import.meta.env.VITE_API_BASE || 'http://localhost:8000';
  
  // Core app state
  const [chatHistory, setChatHistory] = useState([]);
  const [user, setUser] = useState(null);
  const [isOnline, setIsOnline] = useState(navigator.onLine);
  const [notifications, setNotifications] = useState([]);

  // Enhanced therapy state
  const [therapyState, dispatchTherapy] = useReducer(therapyReducer, initialTherapyState);

  // UI state
  const [uiState, setUiState] = useState({
    showCrisisPanel: false,
    showTherapyStats: false,
    showSettings: false,
    darkMode: false,
    sidebarOpen: false
  });

  // Notification management
  const addNotification = (notification) => {
    const id = Date.now();
    const newNotification = { id, ...notification, timestamp: Date.now() };
    setNotifications(prev => [...prev, newNotification]);
    
    // Auto-remove after 5 seconds unless it's a crisis notification
    if (notification.type !== 'crisis') {
      setTimeout(() => {
        removeNotification(id);
      }, 5000);
    }
  };

  const removeNotification = (id) => {
    setNotifications(prev => prev.filter(notif => notif.id !== id));
  };

  // Therapy actions
  const therapyActions = {
    setTherapyMode: (isTherapy) => 
      dispatchTherapy({ type: 'SET_THERAPY_MODE', payload: isTherapy }),
    
    setCurrentModality: (modality) => 
      dispatchTherapy({ type: 'SET_CURRENT_MODALITY', payload: modality }),
    
    updateSessionCount: (count) => 
      dispatchTherapy({ type: 'SET_SESSION_COUNT', payload: count }),
    
    setCrisisLevel: (level) => {
      dispatchTherapy({ type: 'SET_CRISIS_LEVEL', payload: level });
      
      // Auto-show crisis panel for high crisis levels
      if (level >= 4) {
        setUiState(prev => ({ ...prev, showCrisisPanel: true }));
        addNotification({
          type: 'crisis',
          title: 'Crisis Support Available',
          message: 'Immediate help resources are ready for you.',
          persistent: true
        });
      }
    },
    
    updateTherapyStats: (stats) => 
      dispatchTherapy({ type: 'UPDATE_THERAPY_STATS', payload: stats }),
    
    setSafetyPlan: (plan) => 
      dispatchTherapy({ type: 'SET_SAFETY_PLAN', payload: plan }),
    
    addMoodEntry: (mood) => 
      dispatchTherapy({ type: 'ADD_MOOD_ENTRY', payload: mood }),
    
    addSkillLearned: (skill) => 
      dispatchTherapy({ type: 'ADD_SKILL_LEARNED', payload: skill }),
    
    updateProgress: (progress) => 
      dispatchTherapy({ type: 'UPDATE_PROGRESS', payload: progress }),
    
    resetTherapyState: () => 
      dispatchTherapy({ type: 'RESET_THERAPY_STATE' })
  };

  // UI actions
  const uiActions = {
    toggleCrisisPanel: () => 
      setUiState(prev => ({ ...prev, showCrisisPanel: !prev.showCrisisPanel })),
    
    toggleTherapyStats: () => 
      setUiState(prev => ({ ...prev, showTherapyStats: !prev.showTherapyStats })),
    
    toggleSettings: () => 
      setUiState(prev => ({ ...prev, showSettings: !prev.showSettings })),
    
    toggleDarkMode: () => 
      setUiState(prev => ({ ...prev, darkMode: !prev.darkMode })),
    
    toggleSidebar: () => 
      setUiState(prev => ({ ...prev, sidebarOpen: !prev.sidebarOpen })),
    
    closePanels: () => 
      setUiState(prev => ({ 
        ...prev, 
        showCrisisPanel: false, 
        showTherapyStats: false, 
        showSettings: false 
      }))
  };

  // Enhanced chat management
  const addMessage = (message) => {
    setChatHistory(prev => [...prev, {
      ...message,
      id: Date.now(),
      timestamp: new Date().toISOString()
    }]);
  };

  const clearChatHistory = () => {
    setChatHistory([]);
  };

  // Network status monitoring
  useEffect(() => {
    const handleOnline = () => setIsOnline(true);
    const handleOffline = () => {
      setIsOnline(false);
      addNotification({
        type: 'warning',
        title: 'Connection Lost',
        message: 'Working offline - some features may be limited.'
      });
    };

    window.addEventListener('online', handleOnline);
    window.addEventListener('offline', handleOffline);

    return () => {
      window.removeEventListener('online', handleOnline);
      window.removeEventListener('offline', handleOffline);
    };
  }, []);

  // Initialize app
  useEffect(() => {
    const initializeApp = async () => {
      try {
        await axios.get(`${API_BASE}/ping`);
        console.log('Backend connection successful');
        
        // Load therapy stats if user is authenticated
        const token = localStorage.getItem('token');
        if (token) {
          try {
            const statsResponse = await axios.get(`${API_BASE}/api/v0/bot/therapy-stats`, {
              headers: { Authorization: `Bearer ${token}` }
            });
            therapyActions.updateTherapyStats(statsResponse.data);
          } catch (error) {
            console.log('No therapy stats available yet');
          }
        }
      } catch (error) {
        console.error('Backend connection failed:', error);
        addNotification({
          type: 'error',
          title: 'Connection Error',
          message: 'Unable to connect to server. Please check your connection.'
        });
      }
    };

    initializeApp();
  }, []);

  // Persist UI preferences
  useEffect(() => {
    const savedPreferences = localStorage.getItem('uiPreferences');
    if (savedPreferences) {
      try {
        const parsed = JSON.parse(savedPreferences);
        setUiState(prev => ({ ...prev, ...parsed }));
      } catch (error) {
        console.error('Failed to load UI preferences');
      }
    }
  }, []);

  useEffect(() => {
    const { darkMode, sidebarOpen } = uiState;
    localStorage.setItem('uiPreferences', JSON.stringify({ darkMode, sidebarOpen }));
  }, [uiState.darkMode, uiState.sidebarOpen]);

  const contextValue = {
    // Core state
    chatHistory,
    setChatHistory,
    user,
    setUser,
    isOnline,
    
    // Enhanced therapy state
    therapyState,
    therapyActions,
    
    // UI state
    uiState,
    uiActions,
    
    // Notifications
    notifications,
    addNotification,
    removeNotification,
    
    // Chat management
    addMessage,
    clearChatHistory,
    
    // API base
    API_BASE
  };

  return (
    <AppContext.Provider value={contextValue}>
      {children}
    </AppContext.Provider>
  );
};

export const useAppContext = () => {
  const context = useContext(AppContext);
  if (!context) {
    throw new Error('useAppContext must be used within an AppProvider');
  }
  return context;
};
