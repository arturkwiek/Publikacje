
value = avgmax = avgmin = max_increse_coef = min_increse_coef = max_decrese_coef = min_decrese_coef = 0

if(value>avgmax):
	avgmax+=(value-avgmax)*max_increse_coef
else:
	avgmax+=(value-avgmax)*max_decrese_coef

if(value<avgmin):
	avgmin+=(value-avgmin)*min_decrese_coef
else:
	avgmin+=(value-avgmin)*min_increse_coef

