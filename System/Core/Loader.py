import os
import importlib.util

class plugins:
	pluginTree	= list()
	modules		= dict()
	def __init__(self,path):
		self.path 	= path
	def crawler(self):
		for top,dirs,files in os.walk(self.path):
			for sub in files:
				if(sub.endswith('.py') and sub != '__init__.py'):
					# Calculate relative path components
					rel_path = os.path.relpath(os.path.join(top, sub), self.path)
					# Remove .py extension
					rel_path_no_ext = os.path.splitext(rel_path)[0]
					# Split by separator to get components
					self.pluginTree.append(rel_path_no_ext.split(os.sep))
		
	def load(self):
		for plugin in self.pluginTree:
			name = plugin[-1]
			# Join with / for dictionary key as internal representation seems to expect it
			item 	= '/'.join(plugin)
			
			file_path = os.path.join(self.path, *plugin) + '.py'
			
			spec = importlib.util.spec_from_file_location(name, file_path)
			if spec and spec.loader:
				module = importlib.util.module_from_spec(spec)
				spec.loader.exec_module(module)
				self.modules.update({item:module.Module()})
		
