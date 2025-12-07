import { useState } from 'react';
import { Menu, X } from 'lucide-react';
import { Link } from 'react-router-dom';

const Navbar = () => {
  const [isMenuOpen, setIsMenuOpen] = useState(false);

  return (
    <nav className="py-6 px-6 md:px-12 lg:px-24 bg-gradient-to-r from-white/80 via-blue-50/50 to-purple-50/50 backdrop-blur-md">
      <div className="container mx-auto flex justify-between items-center">
        <div className="flex items-center">
          <span className="bg-gradient-to-r from-blue-600 via-purple-600 to-pink-600 bg-clip-text text-transparent font-bold text-2xl">EmpathyBot</span>
        </div>

        {/* Desktop Navigation */}
        <div className="hidden md:flex items-center space-x-8">
          <a href="#how-it-works" className="text-slate-600 hover:text-blue-600 transition-all duration-300 font-medium hover:scale-105">
            How It Works
          </a>
          <a href="#features" className="text-slate-600 hover:text-purple-600 transition-all duration-300 font-medium hover:scale-105">
            Features
          </a>
          <a href="#about" className="text-slate-600 hover:text-pink-600 transition-all duration-300 font-medium hover:scale-105">
            About
          </a>
          <Link
            to="/signup"
            className="bg-gradient-to-r from-blue-500 to-purple-500 hover:from-blue-600 hover:to-purple-600 text-white py-2 px-6 rounded-full transition-all duration-300 shadow-lg hover:shadow-xl hover:scale-105 font-medium"
          >
            Try EmpathyBot Free
          </Link>
        </div>

        {/* Mobile Menu Button */}
        <div className="md:hidden">
          <button onClick={() => setIsMenuOpen(!isMenuOpen)} className="text-blue-600 hover:text-purple-600 transition-colors">
            {isMenuOpen ? <X size={24} /> : <Menu size={24} />}
          </button>
        </div>
      </div>

      {/* Mobile Menu */}
      {isMenuOpen && (
        <div className="md:hidden absolute top-20 left-0 right-0 bg-gradient-to-br from-white via-blue-50/50 to-purple-50/50 backdrop-blur-md shadow-xl border border-blue-200/50 z-10 py-6 px-6 rounded-lg mx-4">
          <div className="flex flex-col space-y-4">
            <a
              href="#how-it-works"
              className="text-slate-600 hover:text-blue-600 transition-all duration-300 py-2 font-medium hover:bg-blue-50 rounded-lg px-2"
              onClick={() => setIsMenuOpen(false)}
            >
              How It Works
            </a>
            <a
              href="#features"
              className="text-slate-600 hover:text-purple-600 transition-all duration-300 py-2 font-medium hover:bg-purple-50 rounded-lg px-2"
              onClick={() => setIsMenuOpen(false)}
            >
              Features
            </a>
            <a
              href="#about"
              className="text-slate-600 hover:text-pink-600 transition-all duration-300 py-2 font-medium hover:bg-pink-50 rounded-lg px-2"
              onClick={() => setIsMenuOpen(false)}
            >
              About
            </a>
            <Link
              to="/signup"
              className="bg-gradient-to-r from-blue-500 to-purple-500 hover:from-blue-600 hover:to-purple-600 text-white py-3 px-6 rounded-full transition-all duration-300 w-full text-center font-medium shadow-lg hover:shadow-xl"
            >
              Try EmpathyBot Free
            </Link>
          </div>
        </div>
      )}
    </nav>
  );
};

export default Navbar;
