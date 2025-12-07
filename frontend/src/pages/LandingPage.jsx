import Hero from '../components/landing/Hero';
import HowItWorks from '../components/landing/HowItWorks';
import Navbar from '../components/landing/NavBar';
import About from '../components/landing/About';
import Footer from '../components/landing/Footer';
import Features from '../components/landing/Features';
import useAuthAPI from '../libs/api_auth';
import { useNavigate } from 'react-router-dom';
import { useEffect } from 'react';

const LandingPage = () => {
  const { isTokenValid } = useAuthAPI();
  const navigate = useNavigate();

  useEffect(() => {
    if (isTokenValid()) {
      navigate('/chat');
    }
  }, []);

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 via-purple-50 to-pink-50 text-slate-700">
      <Navbar />
      <main>
        <Hero />
        <HowItWorks />
        <div className="py-20 px-5 text-center bg-gradient-to-r from-white via-blue-50/30 to-purple-50/30">
          <div className="font-bold text-4xl text-gradient-primary my-5">
            Privacy is the Priority.
          </div>
          <div className="text-lg my-3 text-slate-600 max-w-2xl mx-auto">
            Your exact chat history isn't stored <br />
            So you can speak freely, without ever feeling watched.
          </div>
        </div>
        <Features />
        <About />
      </main>
      <Footer />
    </div>
  );
};

export default LandingPage;
