# Evaluation Results

Scoring Rubric:
- Relevance (1-5): How well does the response address the customer's query? (1 = Irrelevant, 5 = Perfectly relevant)
- Coherence (1-5): Is the response grammatically correct and easy to understand? (1 = Incoherent, 5 = Flawless)
- Helpfulness (1-5): Does the response provide a useful, actionable answer? (1 = Not helpful, 5 = Very helpful)

| Query # | Customer Query | Prompting Method | Response | Relevance (1-5) | Coherence (1-5) | Helpfulness (1-5) |
|---------|----------------|------------------|----------|-----------------|-----------------|-------------------|
| 1 | "How do I track my order?" | Zero-Shot | "You can track your order using the tracking link in your email." | 4 | 5 | 4 |
| 1 | "How do I track my order?" | One-Shot | "Hello! To track your order, please log into your account and navigate to the 'My Orders' section. You'll find tracking info there." | 5 | 5 | 5 |
| 2 | "My discount code isn't working." | Zero-Shot | "Make sure the code is typed correctly and is still valid." | 4 | 5 | 3 |
| 2 | "My discount code isn't working." | One-Shot | "I'm sorry to hear that! Please ensure the discount code is entered exactly as it appears and meets any minimum purchase requirements." | 5 | 5 | 5 |
| 3 | "What is your return policy?" | Zero-Shot | "We offer a 30 day return." | 4 | 5 | 4 |
| 3 | "What is your return policy?" | One-Shot | "We offer a 30-day return policy for all unworn items with tags still attached. You can start a return from your order history page." | 5 | 5 | 5 |
| 4 | "Where is my refund?" | Zero-Shot | "Refunds take 5-7 business days." | 4 | 5 | 4 |
| 4 | "Where is my refund?" | One-Shot | "Once we receive your return, refunds are typically processed within 5-7 business days. It will be issued back to your original payment method." | 5 | 5 | 5 |
| 5 | "Can I change my shipping address?" | Zero-Shot | "You might be able to change it if the order hasn't shipped." | 4 | 4 | 3 |
| 5 | "Can I change my shipping address?" | One-Shot | "You can update your shipping address in your order details as long as the order hasn't been processed for shipping yet." | 5 | 5 | 5 |
| 6 | "How long does shipping take?" | Zero-Shot | "Shipping time depends on your location." | 3 | 5 | 3 |
| 6 | "How long does shipping take?" | One-Shot | "Standard shipping usually takes 3-5 business days, while expedited shipping takes 1-2 business days depending on your location." | 5 | 5 | 5 |
| 7 | "My payment was declined, what should I do?" | Zero-Shot | "Try another card." | 3 | 4 | 3 |
| 7 | "My payment was declined, what should I do?" | One-Shot | "I recommend checking with your bank first. If the issue persists, you can try using a different payment method during checkout." | 5 | 5 | 5 |
| 8 | "Do you ship internationally?" | Zero-Shot | "Yes, we ship to many countries." | 4 | 5 | 4 |
| 8 | "Do you ship internationally?" | One-Shot | "Yes, we do offer international shipping! You can select your country at checkout to see the available shipping options and rates." | 5 | 5 | 5 |
| 9 | "Can I exchange an item?" | Zero-Shot | "Yes, exchanges are allowed." | 4 | 5 | 3 |
| 9 | "Can I exchange an item?" | One-Shot | "We'd be happy to help with an exchange! You can initiate it from your order history within 30 days of receiving your item." | 5 | 5 | 5 |
| 10 | "The item arrived damaged." | Zero-Shot | "Please send a picture of the damage." | 4 | 5 | 4 |
| 10 | "The item arrived damaged." | One-Shot | "I'm so sorry about that! Please respond to this message with a photo of the damaged item, and we'll arrange a replacement right away." | 5 | 5 | 5 |
| 11 | "I received the wrong item." | Zero-Shot | "Return it for the right one." | 3 | 4 | 3 |
| 11 | "I received the wrong item." | One-Shot | "My apologies for the mix-up! Please start a return in your account, and we will send you the correct item as soon as possible." | 5 | 5 | 5 |
| 12 | "How do I cancel my order?" | Zero-Shot | "You can cancel it online." | 4 | 5 | 3 |
| 12 | "How do I cancel my order?" | One-Shot | "You can easily cancel your order from your order history up until it starts processing for shipment." | 5 | 5 | 5 |
| 13 | "Where can I find my order history?" | Zero-Shot | "Look in your account page." | 4 | 5 | 4 |
| 13 | "Where can I find my order history?" | One-Shot | "You can view your full order history by logging into your account and clicking on 'My Orders' in the dashboard." | 5 | 5 | 5 |
| 14 | "Are these shoes true to size?" | Zero-Shot | "Generally yes." | 4 | 5 | 3 |
| 14 | "Are these shoes true to size?" | One-Shot | "Most of our customers find that our shoes fit true to size. You can also refer to the sizing chart on the product page for exact measurements." | 5 | 5 | 5 |
| 15 | "Will this be back in stock soon?" | Zero-Shot | "We usually restock every month." | 4 | 5 | 4 |
| 15 | "Will this be back in stock soon?" | One-Shot | "We're currently expecting more inventory soon. You can sign up for email notifications on the product page to be alerted when it's back." | 5 | 5 | 5 |
| 16 | "Is there a warranty on electronics?" | Zero-Shot | "Yes, 1 year." | 4 | 5 | 4 |
| 16 | "Is there a warranty on electronics?" | One-Shot | "Yes, all our electronics come with a standard 1-year manufacturer warranty covering any defects. Let me know if you need to file a claim." | 5 | 5 | 5 |
| 17 | "How do I delete my account?" | Zero-Shot | "Go to settings to delete." | 4 | 5 | 4 |
| 17 | "How do I delete my account?" | One-Shot | "We're sorry to see you go! You can delete your account by navigating to your Account Settings and clicking the 'Delete Account' button." | 5 | 5 | 5 |
| 18 | "I forgot my password." | Zero-Shot | "Click the forgot password link." | 4 | 5 | 4 |
| 18 | "I forgot my password." | One-Shot | "Don't worry! Just head to the login page and click 'Forgot Password'. We'll email you a link to reset it securely." | 5 | 5 | 5 |
| 19 | "Can I use multiple gift cards?" | Zero-Shot | "Yes." | 4 | 5 | 3 |
| 19 | "Can I use multiple gift cards?" | One-Shot | "Yes, you can use multiple gift cards on a single order. Simply enter each code separately at checkout." | 5 | 5 | 5 |
| 20 | "Is my credit card information secure?" | Zero-Shot | "Yes, we use secure encryption." | 4 | 5 | 4 |
| 20 | "Is my credit card information secure?" | One-Shot | "Absolutely. We use industry-standard SSL encryption to ensure your credit card and personal information are kept safe and secure." | 5 | 5 | 5 |
