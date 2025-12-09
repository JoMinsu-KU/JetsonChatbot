#!/bin/bash

# ============================================
# Jetson Orin Nano - Gemini Chatbot Setup Script
# ============================================

set -e

echo "============================================"
echo "  Jetson Orin Nano Gemini Chatbot Setup"
echo "============================================"
echo ""

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Get the directory where this script is located
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

echo -e "${YELLOW}[1/5]${NC} Updating apt and installing python3-venv..."
sudo apt update
sudo apt install -y python3-venv python3-pip

echo ""
echo -e "${YELLOW}[2/5]${NC} Creating Python virtual environment..."
if [ -d "venv" ]; then
    echo "Virtual environment already exists. Removing and recreating..."
    rm -rf venv
fi
python3 -m venv venv
echo -e "${GREEN}✓${NC} Virtual environment created at ./venv"

echo ""
echo -e "${YELLOW}[3/5]${NC} Installing Python dependencies..."
source venv/bin/activate
python3 -m pip install --upgrade pip
python3 -m pip install -r requirements.txt
echo -e "${GREEN}✓${NC} Dependencies installed successfully"

echo ""
echo -e "${YELLOW}[4/5]${NC} Configuring Google API Key..."
echo ""
read -p "Enter your Google API Key (leave blank to configure later via UI): " API_KEY

if [ -n "$API_KEY" ]; then
    echo "GOOGLE_API_KEY=$API_KEY" > .env
    echo -e "${GREEN}✓${NC} API Key saved to .env file"
else
    if [ ! -f ".env" ]; then
        echo "# Add your Google API Key here" > .env
        echo "GOOGLE_API_KEY=" >> .env
    fi
    echo -e "${YELLOW}!${NC} No API Key provided. You can configure it later via the web UI or edit .env file"
fi

echo ""
echo -e "${YELLOW}[5/5]${NC} Creating run.sh helper script..."
cat > run.sh << 'EOF'
#!/bin/bash

# Get the directory where this script is located
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

# Activate virtual environment
source venv/bin/activate

# Run the Streamlit app
echo "Starting Gemini Chatbot..."
echo "Access the app at: http://localhost:8501"
echo "Press Ctrl+C to stop the server"
echo ""
streamlit run app.py --server.address 0.0.0.0 --server.port 8501
EOF

chmod +x run.sh
echo -e "${GREEN}✓${NC} run.sh created"

echo ""
echo "============================================"
echo -e "${GREEN}  Setup Complete!${NC}"
echo "============================================"
echo ""
echo "To start the chatbot, run:"
echo -e "  ${GREEN}./run.sh${NC}"
echo ""
echo "The app will be available at:"
echo "  - Local: http://localhost:8501"
echo "  - Network: http://$(hostname -I | awk '{print $1}'):8501"
echo ""
if [ -z "$API_KEY" ]; then
    echo -e "${YELLOW}Note:${NC} Don't forget to set your Google API Key!"
    echo "  - Either edit .env file: GOOGLE_API_KEY=your_key_here"
    echo "  - Or enter it in the web UI sidebar"
fi
echo ""