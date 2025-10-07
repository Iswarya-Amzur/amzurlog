#!/usr/bin/env python3
"""
Test AmzurLog v1.1.0 with all dependencies included by default
"""

def test_default_installation():
    """Test that all features work with default installation"""
    print("🧪 Testing AmzurLog v1.1.0 with All Dependencies")
    print("=" * 60)
    
    try:
        # Test basic import
        import amzurlog
        print(f"✅ AmzurLog version {amzurlog.__version__} imported successfully")
        
        # Test basic logging
        amzurlog.info("Testing basic logging functionality")
        print("✅ Basic logging works")
        
        # Test streaming features (should work without extra installs)
        try:
            from amzurlog.streaming_handlers import ELKStreamingHandler
            elk_handler = ELKStreamingHandler("localhost:9200", "test_index")
            print("✅ ELK Streaming handler created successfully")
        except ImportError as e:
            print(f"❌ ELK Streaming failed: {e}")
            return False
        
        # Test exception tracking (should work without extra installs)
        try:
            from amzurlog.exception_handlers import SentryHandler
            # Note: Don't actually connect to Sentry, just test import and creation
            print("✅ Sentry handler imported successfully")
        except ImportError as e:
            print(f"❌ Sentry import failed: {e}")
            return False
        
        # Test performance monitoring
        try:
            from amzurlog import log_performance
            print("✅ Performance decorators available")
        except ImportError as e:
            print(f"❌ Performance decorators failed: {e}")
            return False
        
        print("\n🎉 SUCCESS: All features work with default installation!")
        print("\nNow users can simply run:")
        print("   pip install amzurlog")
        print("And get streaming, exception tracking, and performance monitoring!")
        
        return True
        
    except Exception as e:
        print(f"❌ Test failed: {e}")
        return False

if __name__ == "__main__":
    success = test_default_installation()
    exit(0 if success else 1)