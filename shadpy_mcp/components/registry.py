"""Component registry for managing GUI components."""

from typing import Dict, List, Optional, Type
from .base import BaseComponent, GUIFramework


class ComponentRegistry:
    """Registry for managing GUI components."""
    
    def __init__(self):
        self._components: Dict[str, BaseComponent] = {}
        self._categories: Dict[str, List[str]] = {}
    
    def register(self, component: BaseComponent) -> None:
        """Register a component in the registry.
        
        Args:
            component: The component to register
        """
        name = component.metadata.name.lower()
        self._components[name] = component
        
        # Update categories
        category = component.metadata.category
        if category not in self._categories:
            self._categories[category] = []
        if name not in self._categories[category]:
            self._categories[category].append(name)
    
    def get(self, name: str) -> Optional[BaseComponent]:
        """Get a component by name.
        
        Args:
            name: Component name
            
        Returns:
            Component instance or None if not found
        """
        return self._components.get(name.lower())
    
    def list_components(self) -> List[str]:
        """List all registered component names.
        
        Returns:
            List of component names
        """
        return list(self._components.keys())
    
    def list_by_category(self, category: str) -> List[str]:
        """List components by category.
        
        Args:
            category: Category name
            
        Returns:
            List of component names in the category
        """
        return self._categories.get(category, [])
    
    def list_categories(self) -> List[str]:
        """List all available categories.
        
        Returns:
            List of category names
        """
        return list(self._categories.keys())
    
    def list_by_framework(self, framework: GUIFramework) -> List[str]:
        """List components that support a specific framework.
        
        Args:
            framework: GUI framework
            
        Returns:
            List of component names supporting the framework
        """
        result = []
        for name, component in self._components.items():
            if framework in component.metadata.frameworks:
                result.append(name)
        return result
    
    def search(self, query: str) -> List[str]:
        """Search components by name, description, or tags.
        
        Args:
            query: Search query
            
        Returns:
            List of matching component names
        """
        query = query.lower()
        results = []
        
        for name, component in self._components.items():
            # Search in name
            if query in name:
                results.append(name)
                continue
            
            # Search in description
            if query in component.metadata.description.lower():
                results.append(name)
                continue
            
            # Search in tags
            for tag in component.metadata.tags:
                if query in tag.lower():
                    results.append(name)
                    break
        
        return results
    
    def get_all_metadata(self) -> List[Dict]:
        """Get metadata for all registered components.
        
        Returns:
            List of component metadata dictionaries
        """
        return [component.to_dict() for component in self._components.values()]
    
    def unregister(self, name: str) -> bool:
        """Unregister a component.
        
        Args:
            name: Component name to unregister
            
        Returns:
            True if component was unregistered, False if not found
        """
        name = name.lower()
        if name in self._components:
            component = self._components[name]
            category = component.metadata.category
            
            # Remove from components
            del self._components[name]
            
            # Remove from category
            if category in self._categories and name in self._categories[category]:
                self._categories[category].remove(name)
                # Remove empty category
                if not self._categories[category]:
                    del self._categories[category]
            
            return True
        return False
    
    def clear(self) -> None:
        """Clear all registered components."""
        self._components.clear()
        self._categories.clear()


# Global registry instance
registry = ComponentRegistry()