import { useState, useEffect } from 'react';
import { BrowserRouter as Router, Routes, Route, Navigate } from 'react-router-dom';
import Editor from './components/Editor';
import Login from './components/Login';
import History from './components/History';
import Navbar from './components/Navbar';
import { isAuthenticated } from './services/api';

function App() {
  const [isDark, setIsDark] = useState(true);
  const [isAuth, setIsAuth] = useState(isAuthenticated());

  useEffect(() => {
    if (isDark) {
      document.documentElement.classList.add('dark');
    } else {
      document.documentElement.classList.remove('dark');
    }
  }, [isDark]);

  const toggleTheme = () => setIsDark(!isDark);

  return (
    <Router>
      <div className="min-h-screen bg-gray-50 dark:bg-gray-900 transition-colors">
        <Navbar 
          isDark={isDark} 
          toggleTheme={toggleTheme} 
          isAuth={isAuth}
          setIsAuth={setIsAuth}
        />
        
        <Routes>
          <Route 
            path="/" 
            element={
              isAuth ? <Editor isDark={isDark} /> : <Navigate to="/login" />
            } 
          />
          <Route 
            path="/login" 
            element={
              isAuth ? <Navigate to="/" /> : <Login setIsAuth={setIsAuth} />
            } 
          />
          <Route 
            path="/history" 
            element={
              isAuth ? <History isDark={isDark} /> : <Navigate to="/login" />
            } 
          />
        </Routes>
      </div>
    </Router>
  );
}

export default App;
