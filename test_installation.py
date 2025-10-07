#!/usr/bin/env python3
"""
Test script to verify AmzurLog package installation and functionality
"""

def test_amzurlog_installation():
    """Test basic AmzurLog functionality"""
    print("🧪 Testing AmzurLog Package Installation")
    print("=" * 50)
    
    try:
        # Test basic import
        import amzurlog
        print(f"✅ Successfully imported amzurlog version {amzurlog.__version__}")
        
        # Test basic logging
        amzurlog.info("Basic logging test")
        amzurlog.warning("Warning message test")
        amzurlog.error("Error message test")
        print("✅ Basic logging functions work")
        
        # Test logger creation
        from amzurlog import AmzurLogger, LogLevel
        logger = AmzurLogger("test_logger")
        logger.set_level(LogLevel.DEBUG)
        logger.debug("Debug message from custom logger")
        print("✅ Custom logger creation works")
        
        # Test formatters
        from amzurlog import JSONFormatter, SimpleFormatter
        formatter = JSONFormatter()
        print("✅ Formatters import successfully")
        
        # Test handlers
        from amzurlog import ConsoleHandler, FileHandler
        handler = ConsoleHandler()
        handler.set_formatter(formatter)
        print("✅ Handlers import successfully")
        
        # Test streaming (optional dependencies)
        try:
            from amzurlog.streaming_handlers import StreamingHandler
            print("✅ Streaming handlers available")
        except ImportError as e:
            print(f"⚠️  Streaming handlers not available (optional dependencies): {e}")
        
        # Test exception tracking (optional dependencies) 
        try:
            from amzurlog.exception_tracking import ExceptionTracker
            print("✅ Exception tracking available")
        except ImportError as e:
            print(f"⚠️  Exception tracking not available (optional dependencies): {e}")
        
        # Test specialized loggers
        from amzurlog import SpecializedLoggers, AmzurLogger
        base_logger = AmzurLogger("base")
        specialized = SpecializedLoggers(base_logger)
        api_logger = specialized.api
        api_logger.api_request(
            message="Test API request",
            request_id="test-123",
            method="GET",
            path="/test",
            status_code=200,
            duration=100
        )
        print("✅ Specialized loggers work")
        
        # Test context management
        from amzurlog import log_context
        with log_context(request_id="test-123", user_id="user-456"):
            amzurlog.info("Message with context")
        print("✅ Context management works")
        
        # Test decorators
        from amzurlog import log_performance
        
        @log_performance()
        def test_function():
            import time
            time.sleep(0.1)
            return "test result"
        
        result = test_function()
        print("✅ Performance decorators work")
        
        print("\n🎉 All tests passed! AmzurLog is ready to use.")
        
        return True
        
    except Exception as e:
        print(f"❌ Test failed: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    success = test_amzurlog_installation()
    exit(0 if success else 1)