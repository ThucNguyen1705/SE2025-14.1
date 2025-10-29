#!/bin/bash

mkdir -p ./cyclegan/checkpoints/style_vangogh_pretrained/
mkdir -p ./cyclegan/checkpoints/style_monet_pretrained/
mkdir -p ./cyclegan/checkpoints/horse2zebra_pretrained/

LINK_VANGOGH="http://efrosgans.eecs.berkeley.edu/cyclegan/pretrained_models/style_vangogh.pth" 
LINK_MONET="http://efrosgans.eecs.berkeley.edu/cyclegan/pretrained_models/style_monet.pth" 
LINK_HORSE2ZEBRA="http://efrosgans.eecs.berkeley.edu/cyclegan/pretrained_models/horse2zebra.pth" 

echo "Dang tai model Van Gogh..."
wget -N $LINK_VANGOGH -O ./cyclegan/checkpoints/style_vangogh_pretrained/latest_net_G.pth

echo "Dang tai model Monet..."
wget -N $LINK_MONET -O ./cyclegan/checkpoints/style_monet_pretrained/latest_net_G.pth

echo "Dang tai model Horse2Zebra..."
wget -N $LINK_HORSE2ZEBRA -O ./cyclegan/checkpoints/horse2zebra_pretrained/latest_net_G.pth

echo "Xong!"
