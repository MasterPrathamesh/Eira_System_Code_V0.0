#!/usr/bin/env python3
"""
Master Test Runner for EmpathyBot Backend
=========================================

This script runs all individual service tests and the complete integration test
to validate the entire EmpathyBot production environment.

Usage:
    python run_all_tests.py [--service SERVICE_NAME] [--skip-integration]

Options:
    --service SERVICE_NAME    Run only specific service test (mongodb, redis, pinecone, openai, email)
    --skip-integration       Skip the integration test
    --verbose                Show detailed output
"""

import argparse
import asyncio
import subprocess
import sys
import time
from datetime import datetime

def run_test_script(script_name, description):
    """Run a test script and return success status."""
    print(f"\n🔍 Running {description}...")
    print("=" * 60)

    try:
        start_time = time.time()
        result = subprocess.run(
            [sys.executable, script_name],
            capture_output=True,
            text=True,
            timeout=120  # 2 minute timeout
        )
        end_time = time.time()
        duration = end_time - start_time

        if result.returncode == 0:
            print(f"✅ {description} PASSED ({duration:.1f}s)")
            if result.stdout:
                print("📋 Output:")
                print(result.stdout)
            return True
        else:
            print(f"❌ {description} FAILED ({duration:.1f}s)")
            if result.stderr:
                print("🚨 Error Output:")
                print(result.stderr)
            if result.stdout:
                print("📋 Standard Output:")
                print(result.stdout)
            return False

    except subprocess.TimeoutExpired:
        print(f"⏰ {description} TIMEOUT (>120s)")
        return False
    except Exception as e:
        print(f"💥 {description} ERROR: {e}")
        return False

async def run_integration_test():
    """Run the integration test asynchronously."""
    print(f"\n🔍 Running Complete Integration Test...")
    print("=" * 60)

    try:
        start_time = time.time()

        # Import and run integration test
        from test_integration import main as integration_main
        exit_code = await integration_main()

        end_time = time.time()
        duration = end_time - start_time

        if exit_code == 0:
            print(f"✅ Integration Test PASSED ({duration:.1f}s)")
            return True
        else:
            print(f"❌ Integration Test FAILED ({duration:.1f}s)")
            return False

    except Exception as e:
        print(f"💥 Integration Test ERROR: {e}")
        return False

def print_environment_info():
    """Print environment information."""
    print("🌍 Environment Information")
    print("=" * 60)
    print(f"Python Version: {sys.version}")
    print(f"Test Time: {datetime.now().isoformat()}")
    print(f"Working Directory: {sys.path[0]}")

    # Check for .env file
    import os
    env_path = ".env"
    if os.path.exists(env_path):
        print(f"✅ Environment file found: {env_path}")
    else:
        print(f"⚠️ Environment file not found: {env_path}")

    print()

def check_dependencies():
    """Check if all required dependencies are installed."""
    print("📦 Checking Dependencies...")
    print("-" * 40)

    required_packages = [
        "pymongo", "redis", "pinecone", "openai", "fastapi", "python-dotenv"
    ]

    missing_packages = []

    for package in required_packages:
        try:
            __import__(package.replace("-", "_"))
            print(f"✅ {package}")
        except ImportError:
            print(f"❌ {package} - MISSING")
            missing_packages.append(package)

    if missing_packages:
        print(f"\n🚨 Missing packages: {', '.join(missing_packages)}")
        print("💡 Install with: pip install -r requirements.txt")
        return False

    print("✅ All dependencies available")
    return True

async def main():
    """Main test runner function."""
    parser = argparse.ArgumentParser(description="Run EmpathyBot backend tests")
    parser.add_argument("--service", choices=["mongodb", "redis", "pinecone", "openai", "email"],
                       help="Run only specific service test")
    parser.add_argument("--skip-integration", action="store_true",
                       help="Skip the integration test")
    parser.add_argument("--verbose", action="store_true",
                       help="Show detailed output")

    args = parser.parse_args()

    print("🚀 EmpathyBot Backend Test Suite")
    print("=" * 60)
    print(f"Started at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print()

    # Environment and dependency checks
    print_environment_info()

    if not check_dependencies():
        print("\n❌ Dependency check failed - cannot proceed with tests")
        return 1

    # Define all tests
    service_tests = {
        "mongodb": ("test_mongodb.py", "MongoDB Connection Test"),
        "redis": ("test_redis.py", "Redis Connection Test"),
        "pinecone": ("test_pinecone.py", "Pinecone Vector Database Test"),
        "openai": ("test_openai.py", "OpenAI API Test"),
        "email": ("test_email.py", "Email Service Test"),
    }

    results = {}
    start_time = time.time()

    # Run specific service test if requested
    if args.service:
        script, description = service_tests[args.service]
        results[args.service] = run_test_script(script, description)
    else:
        # Run all service tests
        print("\n📋 Running Individual Service Tests...")
        for service, (script, description) in service_tests.items():
            results[service] = run_test_script(script, description)

    # Run integration test
    if not args.skip_integration and (not args.service or args.service == "integration"):
        results["integration"] = await run_integration_test()

    # Generate final report
    end_time = time.time()
    total_duration = end_time - start_time

    print("\n📊 Final Test Report")
    print("=" * 60)
    print(f"Total Duration: {total_duration:.1f} seconds")
    print(f"Tests Run: {len(results)}")

    # Individual results
    passed = 0
    failed = 0

    print("\n🔧 Individual Test Results:")
    for test_name, success in results.items():
        status_icon = "✅" if success else "❌"
        print(f"   {status_icon} {test_name.title().replace('_', ' ')}")
        if success:
            passed += 1
        else:
            failed += 1

    # Overall status
    print(f"\n📈 Summary: {passed} passed, {failed} failed")

    if failed == 0:
        print("🎉 ALL TESTS PASSED - EmpathyBot backend is production ready!")
        exit_code = 0
    else:
        print("❌ SOME TESTS FAILED - Check individual test outputs above")
        exit_code = 1

    # Critical service analysis
    critical_services = ["mongodb", "redis", "openai"]
    critical_failures = [service for service in critical_services
                         if service in results and not results[service]]

    if critical_failures:
        print(f"🚨 CRITICAL SERVICES FAILED: {', '.join(critical_failures)}")
        print("💡 These services must be fixed before production deployment")
        exit_code = 1

    # Next steps
    print("\n🚀 Next Steps:")
    if exit_code == 0:
        print("   1. ✅ All services configured correctly")
        print("   2. 🚀 Ready for production deployment")
        print("   3. 📊 Set up monitoring and alerting")
        print("   4. 🔐 Review security configurations")
    else:
        print("   1. 🔧 Fix failed service configurations")
        print("   2. 📋 Rerun tests after fixes: python run_all_tests.py")
        print("   3. 📚 Check setup instructions in individual test files")
        print("   4. 💬 Contact support if issues persist")

    return exit_code

if __name__ == "__main__":
    try:
        exit_code = asyncio.run(main())
        sys.exit(exit_code)
    except KeyboardInterrupt:
        print("\n⚠️ Test suite interrupted by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Test suite failed with unexpected error: {e}")
        sys.exit(1)