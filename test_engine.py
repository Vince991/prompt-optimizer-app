import unittest
from unittest.mock import MagicMock, patch
from engine.strategies import Strategy
from engine.llm_client import LLMClient
from engine.optimizer import PromptOptimizer

class TestStrategyEngine(unittest.TestCase):
    
    @patch('engine.llm_client.genai.GenerativeModel')
    def test_gemini_optimization(self, mock_model_class):
        # Setup Mock
        mock_model_instance = MagicMock()
        mock_response = MagicMock()
        mock_response.text = "Optimized Prompt Content"
        mock_model_instance.generate_content.return_value = mock_response
        mock_model_class.return_value = mock_model_instance

        # Initialize
        client = LLMClient(api_key="dummy_key", provider="gemini")
        optimizer = PromptOptimizer()
        
        # Test Data
        user_input = "Write a poem about code."
        strategy = Strategy.ZERO_SHOT
        
        # Execute
        result = optimizer.optimize(user_input, strategy, client)
        
        # Verify
        self.assertEqual(result, "Optimized Prompt Content")
        mock_model_instance.generate_content.assert_called_once()
        print("Gemini Optimization Test Passed!")

    @patch('engine.llm_client.OpenAI')
    def test_custom_optimization(self, mock_openai_class):
        # Setup Mock
        mock_client_instance = MagicMock()
        mock_response = MagicMock()
        mock_response.choices[0].message.content = "Custom Optimized Content"
        mock_client_instance.chat.completions.create.return_value = mock_response
        mock_openai_class.return_value = mock_client_instance

        # Initialize
        client = LLMClient(api_key="dummy_key", provider="custom")
        optimizer = PromptOptimizer()
        
        # Test Data
        user_input = "Write a poem about code."
        strategy = Strategy.COT
        
        # Execute
        result = optimizer.optimize(user_input, strategy, client)
        
        # Verify
        self.assertEqual(result, "Custom Optimized Content")
        mock_client_instance.chat.completions.create.assert_called_once()
        print("Custom Optimization Test Passed!")

if __name__ == '__main__':
    unittest.main()
